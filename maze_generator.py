from cell import Cell
import random
import sys


class MazeGenerator:
    """Generates a maze using recursive DFS backtracking.

    This class is responsible for:
    - creating the maze grid
    - retrieving neighboring cells
    - removing walls between cells
    - generating paths using recursive DFS
    """

    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit: tuple[int, int],
        seed: int | None = None,
        perfect: bool = True
    ) -> None:
        """Initialize the maze generator.

        Args:
            width: Width of the maze.
            height: Height of the maze.
            entry: Entry coordinates of the maze.
            exit: Exit coordinates of the maze.
            seed: Optional random seed used for
                deterministic maze generation.
        """

        self.width: int = width
        self.height: int = height

        self.entry: tuple[int, int] = entry
        self.exit: tuple[int, int] = exit

        self.maze: list[list[Cell]] = []

        self.seed: int | None = seed
        self.perfect: bool = perfect

        for y in range(height):

            row: list[Cell] = []

            for x in range(width):

                cell: Cell = Cell(x, y)

                row.append(cell)

            self.maze.append(row)

        self.pattern: list[list[bool]] = [
            [False for _ in range(width)]
            for _ in range(height)
        ]
        try:
            self.create_42_pattern()
        except Exception as e:
            print(e)
            sys.exit()

        if self.seed is not None:
            random.seed(self.seed)

        sys.setrecursionlimit(
            self.width * self.height + 100
        )

    # ensure that the cell is not out of bound
    # or has negative values
    def is_valid(self, x: int, y: int) -> bool:
        """Check whether coordinates are inside the maze.

        Args:
            x: Horizontal coordinate to validate.
            y: Vertical coordinate to validate.

        Returns:
            True if the coordinates are valid,
            otherwise False.
        """

        if (
            (x >= 0 and x < self.width)
            and
            (y >= 0 and y < self.height)
        ):
            return True

        else:
            return False

    # get the cells surroanding the current cell
    # so we know how to move
    def get_neighbors(
        self,
        cell: Cell
    ) -> list[tuple[str, Cell]]:
        """Return all valid neighboring cells.

        Args:
            cell: Current maze cell.

        Returns:
            List of neighboring cells paired
            with their directions.
        """

        north_neighbor = (cell.x, cell.y - 1)
        east_neighbor = (cell.x + 1, cell.y)
        south_neighbor = (cell.x, cell.y + 1)
        west_neighbor = (cell.x - 1, cell.y)

        neighbors: list[tuple[str, Cell]] = []

        if self.is_valid(
            north_neighbor[0],
            north_neighbor[1]
        ):

            neighbors.append(
                (
                    "north",
                    self.maze[
                        north_neighbor[1]
                    ][
                        north_neighbor[0]
                    ]
                )
            )

        if self.is_valid(
            east_neighbor[0],
            east_neighbor[1]
        ):

            neighbors.append(
                (
                    "east",
                    self.maze[
                        east_neighbor[1]
                    ][
                        east_neighbor[0]
                    ]
                )
            )

        if self.is_valid(
            south_neighbor[0],
            south_neighbor[1]
        ):

            neighbors.append(
                (
                    "south",
                    self.maze[
                        south_neighbor[1]
                    ][
                        south_neighbor[0]
                    ]
                )
            )

        if self.is_valid(
            west_neighbor[0],
            west_neighbor[1]
        ):

            neighbors.append(
                (
                    "west",
                    self.maze[
                        west_neighbor[1]
                    ][
                        west_neighbor[0]
                    ]
                )
            )

        return neighbors

    # based on one cell, the function will return
    # the neighboring cells that haven't been visited yet.
    def get_unvisited_neighbors(
        self,
        cell: Cell
    ) -> list[tuple[str, Cell]]:
        """Return neighboring cells that were not visited.

        Args:
            cell: Current maze cell.

        Returns:
            List of unvisited neighboring cells
            paired with their directions.
        """

        neighbors: list[tuple[str, Cell]] = (
            self.get_neighbors(cell)
        )

        unvisited_neighbors: list[tuple[str, Cell]] = []

        for direction, neighbor in neighbors:

            if neighbor.visited is False:

                unvisited_neighbors.append(
                    (direction, neighbor)
                )

        return unvisited_neighbors

    def create_42_pattern(self) -> None:
        """Create and embed a centered 42 pattern.

        The pattern cells are marked in the internal
        pattern grid and later excluded from normal
        maze generation so the 42 shape remains
        visible inside the maze.

        Raises:
            Exception: If the entry or exit cell
                overlaps with a pattern cell.
        """

        pattern = [

            "1010111",
            "1010001",
            "1110111",
            "0010100",
            "0010111",
        ]

        pattern_height = len(pattern)

        pattern_width = len(pattern[0])

        if (
            self.height < pattern_height + 2
            or
            self.width < pattern_width + 2
        ):

            print(
                "Maze too small to embed 42 pattern"
            )

            return

        start_row = (
            self.height
            - pattern_height
        ) // 2

        start_col = (
            self.width
            - pattern_width
        ) // 2

        for row_index, row in enumerate(pattern):

            for col_index, value in enumerate(row):

                if value == "1":

                    real_row = (
                        start_row + row_index
                    )

                    real_col = (
                        start_col + col_index
                    )

                    self.pattern[
                        real_row
                    ][
                        real_col
                    ] = True

        entry = self.entry

        exit_ = self.exit

        if (
            self.pattern[
                entry[1]
            ][
                entry[0]
            ]
            or
            self.pattern[
                exit_[1]
            ][
                exit_[0]
            ]
        ):

            raise Exception(
                "Entry/Exit shouldn't "
                "be in the pattern cells"
            )

    def remove_wall(
        self,
        current: Cell,
        direction: str,
        next: Cell
    ) -> None:
        """Remove walls between two neighboring cells.

        Args:
            current: Current maze cell.
            direction: Direction of movement.
            next: Neighboring cell to connect.

        Raises:
            ValueError: If the direction is invalid.
        """

        valid_directions: tuple[str, ...] = (
            "north",
            "east",
            "south",
            "west"
        )

        if direction not in valid_directions:
            raise ValueError(
                f"Invalid direction: {direction}"
            )

        if direction == "north":

            current.north = False
            next.south = False

        elif direction == "east":

            current.east = False
            next.west = False

        elif direction == "south":

            current.south = False
            next.north = False

        elif direction == "west":

            current.west = False
            next.east = False

    def generate_maze(self, current: Cell) -> None:
        """Generate maze paths using recursive DFS.
        The algorithm recursively explores
        unvisited neighboring cells and removes
        walls to create valid passages.

        Args:
            current: Current cell being explored.
        """

        current.visited = True

        unvisited_neighbors = (
            self.get_unvisited_neighbors(current)
        )

        while unvisited_neighbors:

            direction, next_cell = random.choice(
                unvisited_neighbors
            )
            if self.pattern[
                next_cell.y
            ][
                next_cell.x
            ]:

                unvisited_neighbors.remove(
                    (direction, next_cell)
                )

                continue

            self.remove_wall(
                current,
                direction,
                next_cell
            )

            self.generate_maze(next_cell)

            # refresh the unvisited neighbors list
            unvisited_neighbors = (
                self.get_unvisited_neighbors(current)
            )

    def make_imperfect(self) -> None:
        """Remove additional walls to create loops.

        Random walls are removed between neighboring
        cells to introduce multiple possible paths
        and convert a perfect maze into an imperfect
        maze.
        """

        for row in self.maze:

            for cell in row:

                if self.pattern[cell.y][cell.x]:
                    continue

                neighbors = self.get_neighbors(cell)

                for direction, neighbor in neighbors:

                    if self.pattern[neighbor.y][neighbor.x]:
                        continue

                    if random.random() < 0.03:

                        self.remove_wall(
                            cell,
                            direction,
                            neighbor
                        )

    def generate(self) -> None:
        """Generate the maze starting from the entry cell.

        This function:
        - resets all cells to their initial state
        - restores all walls
        - starts recursive DFS generation
        - optionally creates loops for imperfect mazes
        """
        for row in self.maze:

            for cell in row:

                cell.visited = False

                cell.north = True
                cell.east = True
                cell.south = True
                cell.west = True

        start_x = self.entry[0]  # get entry coordinates
        start_y = self.entry[1]  # get entry coordinates

        # finds the starting cell
        start_cell = self.maze[start_y][start_x]

        # calls DFS
        self.generate_maze(start_cell)

        if not self.perfect:
            self.make_imperfect()
