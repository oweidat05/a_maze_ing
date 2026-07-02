from cell import Cell
from maze_solver import MazeSolver


class MazeExporter:
    """Handles maze encoding and file exporting.

    This class is responsible for:
    - encoding maze cells into hexadecimal values
    - converting the maze into exportable text
    - saving the exported maze into a file
    """

    def __init__(
        self,
        solver: MazeSolver
    ) -> None:
        """Initialize the maze exporter.

        Args:
            solver: MazeSolver object containing
                the maze generator and solution path.
        """

        # an object of class solver will have an object
        # of class generator (maze, entry, exit, solution path)
        self.solver: MazeSolver = solver

    def encode_cell(self, cell: Cell) -> str:
        """Encode a maze cell into a hexadecimal value.

        Each wall contributes a numeric value:
            north = 1
            east = 2
            south = 4
            west = 8

        The total value is converted into hexadecimal.

        Args:
            cell: Cell object to encode.

        Returns:
            Hexadecimal string representing
            the cell walls.
        """

        value: int = 0

        if cell.north is True:
            value += 1

        if cell.east is True:
            value += 2

        if cell.south is True:
            value += 4

        if cell.west is True:
            value += 8

        # because hex(13) returns 0xd,
        # we want only d and we want it capitalized.
        return hex(value)[2:].upper()

    def export_maze(self) -> str:
        """Convert the maze into exportable text.

        The exported text contains:
        - encoded maze rows
        - entry coordinates
        - exit coordinates
        - solution path

        Returns:
            Formatted maze export string.
        """

        lines: list[str] = []

        for row in self.solver.generator.maze:

            # temporary list for ONE encoded row
            encoded_row: list[str] = []

            for cell in row:

                encoded_cell: str = self.encode_cell(cell)

                # add the encoded cell to the encoded_row cell
                encoded_row.append(encoded_cell)

            line: str = "".join(encoded_row)

            lines.append(line)

        # add empty line between maze and metadata
        lines.append("")

        # entry
        entry_x = self.solver.generator.entry[0]
        entry_y = self.solver.generator.entry[1]

        lines.append(f"{entry_x},{entry_y}")

        # exit
        exit_x = self.solver.generator.exit[0]
        exit_y = self.solver.generator.exit[1]

        lines.append(f"{exit_x},{exit_y}")

        # solution
        solution: str = self.solver.solve()

        lines.append(solution)

        # convert everything into one final string
        return "\n".join(lines)

    def save_to_file(
        self,
        filename: str,
        content: str
    ) -> None:
        """Save exported maze content into a file.

        Args:
            filename: Name of the output file.
            content: Maze text content to save.
        """

        with open(filename, "w") as file:

            file.write(content)
