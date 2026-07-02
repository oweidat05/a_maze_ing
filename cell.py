class Cell:
    """Represents a single cell in the maze grid.

    Each cell stores:
    - its coordinates inside the maze
    - the state of its four walls
    - whether it has been visited during
      maze generation or solving
    """

    def __init__(self, x: int, y: int) -> None:
        """Initialize a maze cell.

        Args:
            x: Horizontal position of the cell
                inside the maze.
            y: Vertical position of the cell
                inside the maze.
        """

        self.x: int = x
        self.y: int = y

        self.north: bool = True
        self.east: bool = True
        self.south: bool = True
        self.west: bool = True

        self.visited: bool = False
