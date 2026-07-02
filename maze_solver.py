from collections import deque

from cell import Cell
from maze_generator import MazeGenerator


class MazeSolver:
    """Solve the maze using Breadth-First Search (BFS).

    This class is responsible for:
    - traversing the maze
    - finding reachable neighboring cells
    - finding the shortest path from entry to exit
    - converting the final path into directions
    """

    def __init__(
        self,
        generator: MazeGenerator
    ) -> None:
        """Initialize the maze solver.

        Args:
            generator: MazeGenerator object containing
                the maze structure and metadata.
        """

        self.generator: MazeGenerator = generator
        self.path_cells: list[Cell] = []

    def get_reachable_neighbors(
        self,
        cell: Cell
    ) -> list[Cell]:
        """Return neighboring cells reachable through open walls.

        Args:
            cell: Current maze cell.

        Returns:
            List of reachable neighboring cells.
        """

        reachable_neighbors: list[Cell] = []

        neighbors: list[tuple[str, Cell]] = (
            self.generator.get_neighbors(cell)
        )

        for direction, neighbor in neighbors:

            if (
                direction == "north"
                and
                cell.north is False
            ):

                reachable_neighbors.append(
                    neighbor
                )

            elif (
                direction == "east"
                and
                cell.east is False
            ):

                reachable_neighbors.append(
                    neighbor
                )

            elif (
                direction == "south"
                and
                cell.south is False
            ):

                reachable_neighbors.append(
                    neighbor
                )

            elif (
                direction == "west"
                and
                cell.west is False
            ):

                reachable_neighbors.append(
                    neighbor
                )

        return reachable_neighbors

    def solve(self) -> str:
        """Solve the maze using BFS shortest path traversal.

        The algorithm performs a breadth-first search
        starting from the maze entry cell and finds
        the shortest path to the exit cell. The final
        path is reconstructed using parent tracking
        and converted into directional instructions.

        Returns:
            A string containing movement directions
            where:
                N = North
                E = East
                S = South
                W = West
        """

        for row in self.generator.maze:

            for cell in row:

                cell.visited = False

        start_x = self.generator.entry[0]
        start_y = self.generator.entry[1]

        start_cell: Cell = self.generator.maze[
            start_y
        ][
            start_x
        ]

        exit_x = self.generator.exit[0]
        exit_y = self.generator.exit[1]

        exit_cell: Cell = self.generator.maze[
            exit_y
        ][
            exit_x
        ]

        queue: deque[Cell] = deque()

        queue.append(start_cell)

        start_cell.visited = True

        parents: dict[Cell, Cell] = {}

        while queue:

            current: Cell = queue.popleft()

            if current == exit_cell:
                break

            neighbors: list[Cell] = (
                self.get_reachable_neighbors(
                    current
                )
            )

            for neighbor in neighbors:

                if neighbor.visited is False:

                    neighbor.visited = True

                    parents[neighbor] = current

                    queue.append(neighbor)

        path: list[Cell] = []

        path_current: Cell = exit_cell

        while path_current != start_cell:

            path.append(path_current)

            path_current = parents[
                path_current
            ]

        path.append(start_cell)

        path.reverse()

        self.path_cells = path

        directions: list[str] = []

        for i in range(len(path) - 1):

            current_cell: Cell = path[i]

            next_cell: Cell = path[i + 1]

            if next_cell.x == current_cell.x + 1:

                directions.append("E")

            elif next_cell.x == current_cell.x - 1:

                directions.append("W")

            elif next_cell.y == current_cell.y + 1:

                directions.append("S")

            elif next_cell.y == current_cell.y - 1:

                directions.append("N")

        solution: str = "".join(
            directions
        )

        return solution
