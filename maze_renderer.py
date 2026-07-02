from mlx import Mlx
# access to windows, pixels,
# keyboard hooks, images, MLX loop

from maze_generator import MazeGenerator
# access maze structure

from maze_solver import MazeSolver
# access solution path
from maze_themes import themes, MazeTheme

from cell import Cell
import os
import random


class MazeRenderer:

    """Render the maze graphically using MLX.

    This class handles:
    - window creation
    - image buffer management
    - maze drawing
    - solution rendering
    - keyboard interaction
    """

    def __init__(
        self,
        generator: MazeGenerator,
        solver: MazeSolver
    ) -> None:
        """Create the renderer and initialize MLX resources.

    Args:
        generator: Generated maze structure.
        solver: Maze solution provider.
        """

        # Store maze data
        self.generator: MazeGenerator = generator
        self.solver: MazeSolver = solver

        # creates an MLX object so we can
        # access the MLX functions
        self.m: Mlx = Mlx()

        # will start the graphical system (MLX session)
        # and gives a pointer to it
        self.mlx_ptr = self.m.mlx_init()

        self.win_width: int = 1920
        self.ui_height: int = 160
        self.win_height: int = 1000

        # creates a specific window and
        # returns a pointer to it
        self.win_ptr = self.m.mlx_new_window(
            self.mlx_ptr,  # which MLX session to use (attach the window to)
            self.win_width,
            self.win_height,
            "A_maze_ing"  # window title
        )

        # creates an empty image (image buffer),
        # same size as the window
        self.img_ptr = self.m.mlx_new_image(
            self.mlx_ptr,
            self.win_width,
            self.win_height
        )

        # gives access to the image pixels
        # data is the pixels storage
        # (every pixel in the created image)

        # bpp is how many bits a pixel uses
        # (32 RGBA each color is 8 bits)

        # size_line is how much memory
        # one row uses (width of a row)
        # fmt is the internal MLX color format

        # Get direct access to the image buffer
        # so pixels can be modified manually.
        self.data, self.bpp, self.size_line, self.fmt = (
            self.m.mlx_get_data_addr(
                self.img_ptr
            )
        )
        # Maximum cell width that fits
        # inside the current window.
        max_cell_width = (
            self.win_width //
            self.generator.width
        )

        max_cell_height = (
            (self.win_height - self.ui_height)
            // self.generator.height
        )

        # Choose the largest possible cell size
        # that fits the maze on screen, while
        # keeping a reasonable upper limit.
        self.cell_size = min(
            max_cell_width,
            max_cell_height,
            35
        )

        # Final maze dimensions in pixels.
        self.maze_width = (
            self.generator.width
            * self.cell_size
        )

        self.maze_height = (
            self.generator.height
            * self.cell_size
        )
        # Center the maze horizontally.
        self.offset_x = (
            self.win_width - self.maze_width
        ) // 2
        # Leave some space at the top
        # before drawing the maze.
        self.offset_y = 40

        # by default color
        self.theme: MazeTheme = themes["red"]
        # change the color dynamically
        self.theme_names = list(
            themes.keys())
        # Show the solution path by default.
        self.show_solution: bool = True

    def put_pixel(
        self,
        x: int,
        y: int,
        color: int
    ) -> None:
        """Draw a single pixel into the image buffer.

        A bounds check is performed to avoid
        writing outside the window.

        Args:
            x: Horizontal pixel coordinate.
            y: Vertical pixel coordinate.
            color: 32-bit integer color value.
        """

        # Draw one pixel inside the hidden image buffer.

        # Only draw if the pixel is inside
        # the window boundaries.
        if 0 <= x < self.win_width and 0 <= y < self.win_height:

            # Calculate the memory position
            # of this pixel inside the image buffer.
            offset = (

                # Move down y rows.
                y * self.size_line

            ) + (

                # Move right x pixels inside the row.
                # (bpp // 8 converts bits to bytes)
                x * (self.bpp // 8)
            )

            # Write the first byte of the color.
            # Shift right by 24 bits to isolate it.
            self.data[offset] = (
                (color >> 24) & 0xFF
            )

            # Write the second byte.
            self.data[offset + 1] = (
                (color >> 16) & 0xFF
            )

            # Write the third byte.
            self.data[offset + 2] = (
                (color >> 8) & 0xFF
            )

            # Write the last byte.
            self.data[offset + 3] = (
                color & 0xFF
            )

    def fill_background(self) -> None:
        """Fill the entire image with the current floor color."""

        # Visit every pixel in the image buffer.

        # Move through the image row by row
        # starting from the top.
        for y in range(self.win_height):

            # Move left to right across
            # the current row.
            for x in range(self.win_width):

                # Paint the current pixel
                # using the theme floor color.
                self.put_pixel(
                    x,
                    y,
                    self.theme.floor_color
                )

    def draw_horizontal_line(
        self,
        start_x: int,  # where the line starts horizontally
        end_x: int,  # where the line ends horizontally
        y: int,  # y-coordinate shared by all pixels in the line
        color: int  # line color
    ) -> None:
        """Draw a horizontal line.

        Args:
            start_x: Starting horizontal position.
            end_x: Ending horizontal position.
            y: Shared vertical position of the line.
            color: Color of the line.
        """

        # Draw a line by coloring pixels
        # from left to right.

        # +1 is needed because range()
        # excludes the ending value.
        for x in range(start_x, end_x + 1):

            # Only x changes.
            # The y coordinate stays fixed,
            # which creates a horizontal line.
            self.put_pixel(
                x,
                y,
                color
            )

    def draw_vertical_line(
        self,
        x: int,  # horizontal position shared
        # by all pixels in the line

        start_y: int,  # where the line starts vertically

        end_y: int,  # where the line ends vertically

        color: int  # line color
    ) -> None:
        """Draw a vertical line.

        Args:
            x: Shared horizontal position of the line.
            start_y: Starting vertical position.
            end_y: Ending vertical position.
            color: Color of the line.
        """

        # Draw a line by coloring pixels
        # from top to bottom.

        # +1 is needed because range()
        # excludes the ending value.
        for y in range(start_y, end_y + 1):

            # Only y changes.
            # The x coordinate stays fixed,
            # which creates a vertical line.
            self.put_pixel(
                x,
                y,
                color
            )

    def draw_rectangle(
        self,
        start_x: int,
        start_y: int,
        width: int,
        height: int,
        color: int
    ) -> None:
        """Draw a filled rectangle.

        Args:
            start_x: Left edge of the rectangle.
            start_y: Top edge of the rectangle.
            width: Rectangle width in pixels.
            height: Rectangle height in pixels.
            color: Rectangle fill color.
        """

        # Visit every pixel inside
        # the rectangle area.
        for y in range(start_y, start_y + height):

            # Move left to right across
            # the current rectangle row.
            for x in range(start_x, start_x + width):

                # Fill the current pixel
                # with the rectangle color.
                self.put_pixel(
                    x,
                    y,
                    color
                )

    def draw_cell(
        self,
        cell: Cell
    ) -> None:
        """Draw a maze cell and its walls.

        Each cell is converted from maze coordinates
        into screen coordinates, then its existing
        walls are rendered.

        Args:
            cell: Maze cell to render.
        """

        # Draw one maze cell based on its
        # position and existing walls.

        # Convert maze coordinates into
        # pixel coordinates on the screen.
        screen_x = (
            cell.x * self.cell_size
        ) + self.offset_x

        screen_y = (
            cell.y * self.cell_size
        ) + self.offset_y

        # Cells that belong to the 42 pattern
        # remain fully closed. Draw them as
        # solid wall blocks.
        if (
            cell.north
            and cell.east
            and cell.south
            and cell.west
        ):

            self.draw_rectangle(
                screen_x,
                screen_y,
                self.cell_size,
                self.cell_size,
                self.theme.wall_color
            )

            return

        # Draw the top wall.
        if cell.north:

            self.draw_horizontal_line(

                # Left edge of the cell.
                screen_x,

                # Right edge of the cell.
                screen_x + self.cell_size,

                # Top edge of the cell.
                screen_y,

                self.theme.wall_color
            )

        # Draw the bottom wall.
        if cell.south:

            self.draw_horizontal_line(
                screen_x,
                screen_x + self.cell_size,
                screen_y + self.cell_size,
                self.theme.wall_color
            )

        # Draw the left wall.
        if cell.west:

            self.draw_vertical_line(
                screen_x,
                screen_y,
                screen_y + self.cell_size,
                self.theme.wall_color
            )

        # Draw the right wall.
        if cell.east:

            self.draw_vertical_line(
                screen_x + self.cell_size,
                screen_y,
                screen_y + self.cell_size,
                self.theme.wall_color
            )

    def draw_maze(self) -> None:
        """Draw the complete maze.

        Iterates through all maze cells and
        renders each one individually.
        """
        # Visit every row in the maze grid.
        for row in self.generator.maze:

            # Draw each cell in the current row.
            for cell in row:

                # draw_cell() is responsible for
                # rendering the walls of the cell.
                self.draw_cell(cell)

    def draw_solution(self) -> None:
        """Draw the maze solution path.

        Each solution cell is rendered as a
        smaller square centered inside the cell.
        """

        # Size of the square used to represent
        # one step of the solution path.
        path_size = self.cell_size // 2

        # Center the solution square
        # inside the maze cell.
        offset = (
            self.cell_size - path_size
        ) // 2

        # Visit every cell that belongs
        # to the solved path.
        for cell in self.solver.path_cells:

            # Never draw the solution over
            # the closed cells used to form
            # the "42" pattern.
            if self.generator.pattern[
                cell.y
            ][
                cell.x
            ]:
                continue

            # Convert maze coordinates
            # into screen coordinates.
            screen_x = (
                cell.x * self.cell_size
            ) + self.offset_x + offset

            screen_y = (
                cell.y * self.cell_size
            ) + self.offset_y + offset

            # Draw the solution marker
            # for the current cell.
            self.draw_rectangle(
                screen_x,
                screen_y,
                path_size,
                path_size,
                self.theme.path_color
            )

    def draw_entry_exit(self) -> None:
        """Draw the maze entry and exit markers.

        The markers are drawn as small colored
        squares centered inside their cells.
        """

        # Size of the entry/exit marker.
        size = self.cell_size // 2

        # Center the marker inside the cell.
        offset = (
            self.cell_size - size
        ) // 2

        # Maze entry coordinates.
        entry_x, entry_y = (
            self.generator.entry
        )

        # Maze exit coordinates.
        exit_x, exit_y = (
            self.generator.exit
        )

        # Draw the entry marker.
        self.draw_rectangle(

            (
                entry_x * self.cell_size
            ) + self.offset_x + offset,

            (
                entry_y * self.cell_size
            ) + self.offset_y + offset,

            size,
            size,

            self.theme.entry_color
        )

        # Draw the exit marker.
        self.draw_rectangle(

            (
                exit_x * self.cell_size
            ) + self.offset_x + offset,

            (
                exit_y * self.cell_size
            ) + self.offset_y + offset,

            size,
            size,

            self.theme.exit_color
        )

    def render_theme(self) -> None:
        """Render the entire maze scene."""

        self.fill_background()
        self.draw_maze()  # draw the maze on the hidden image

        if self.show_solution:
            self.draw_solution()

        self.draw_entry_exit()

        self.draw_horizontal_line(
            0,
            self.win_width,
            self.win_height - self.ui_height,
            self.theme.wall_color
        )
        # copies the hidden image into the visible window.
        self.m.mlx_put_image_to_window(
            self.mlx_ptr,
            self.win_ptr,
            self.img_ptr,
            0,  # x positon to start drawing from (start from the left)
            0  # y position to start drawing from (start from the top)
        )
        self.m.mlx_string_put(
            self.mlx_ptr,
            self.win_ptr,
            20,
            self.win_height - 130,
            self.theme.wall_color,
            "ESC - Exit"
        )

        self.m.mlx_string_put(
            self.mlx_ptr,
            self.win_ptr,
            20,
            self.win_height - 100,
            self.theme.wall_color,
            "R - Regenerate"
        )

        self.m.mlx_string_put(
            self.mlx_ptr,
            self.win_ptr,
            20,
            self.win_height - 70,
            self.theme.wall_color,
            "P - Toggle Path"
        )

        self.m.mlx_string_put(
            self.mlx_ptr,
            self.win_ptr,
            250,
            self.win_height - 130,
            self.theme.wall_color,
            "C - Random Theme",
        )

    def run(self) -> None:
        """Start the renderer and enter the MLX event loop.

        Registers keyboard and window events,
        renders the initial maze, then hands
        control over to MLX.
        """

        # Draw the initial maze scene.
        self.render_theme()

        # MLX calls this function automatically
        # whenever a key is pressed.
        def key_handler(
            keycode: int,
            _param: object
        ) -> None:
            """Handle keyboard input events."""

            # ESC closes the window and exits.
            if keycode == 65307:

                self.m.mlx_destroy_window(
                    self.mlx_ptr,
                    self.win_ptr
                )

                os._exit(0)

            # Switch to the Ocean theme.
            elif keycode == 49:  # key 1

                self.theme = themes["ocean"]
                self.render_theme()

            # Switch to the Fire theme.
            elif keycode == 50:  # key 2

                self.theme = themes["fire"]
                self.render_theme()

            # Switch to the Matrix theme.
            elif keycode == 51:  # key 3

                self.theme = themes["matrix"]
                self.render_theme()

            # Show or hide the solution path.
            elif keycode == 112:  # key P

                self.show_solution = (
                    not self.show_solution
                )

                self.render_theme()

            # Generate a new maze and solve it again.
            elif keycode == 114:  # key R

                # Create a fresh maze layout.
                self.generator.generate()

                # Rebuild the solver for the new maze.
                self.solver = MazeSolver(
                    self.generator
                )

                self.solver.solve()

                self.render_theme()

            # Pick a random theme.
            elif keycode == 99:  # key C

                # Choose one theme name at random.
                random_theme = random.choice(
                    self.theme_names
                )

                self.theme = themes[random_theme]

                self.render_theme()

        # MLX calls this when the window's
        # close button is pressed.
        def close_handler(
            _param: object
        ) -> None:
            """Handle window close event."""

            os._exit(0)

        # Register the keyboard callback.
        # MLX will call key_handler whenever
        # a key is pressed inside the window.
        self.m.mlx_key_hook(
            self.win_ptr,
            key_handler,
            None
        )

        # Register the window close callback.
        self.m.mlx_hook(
            self.win_ptr,
            33,  # DestroyNotify event
            0,
            close_handler,
            None
        )

        # Keep the program alive and
        # listen for events and user input.
        self.m.mlx_loop(
            self.mlx_ptr
        )


'''
what is mlx_ptr?
when mlx_init() is called, MLX creates a graphics
system and returns a reference (ptr) to it,
and we need to keep that reference/pointer,
because everytime we use an MLX operation,
we need to tell it what session of the graphics
system we are working on.
it will also be used in the event loop,
because we will tell it to start the event loop
for this MLX session.
'''
