from typing import Dict, Literal


class MazeTheme:
    """Represents a maze rendering color theme."""

    def __init__(
        self,
        floor_color: int,
        wall_color: int,
        path_color: int,
        entry_color: int,
        exit_color: int
    ) -> None:
        """Initialize a maze theme.

        Args:
            floor_color: Background/floor color.
            wall_color: Maze wall color.
            path_color: Solution path color.
            entry_color: Entry cell color.
            exit_color: Exit cell color.
        """

        self.floor_color: int = floor_color
        self.wall_color: int = wall_color
        self.path_color: int = path_color
        self.entry_color: int = entry_color
        self.exit_color: int = exit_color


ThemeName = Literal[
    "red",
    "green",
    "pink",
    "blue",
    "red-black",
    "purple",
    "yellow-orange",
    "candy",
    "flower",
    "coffee",
    "light_blue",
    "mint",
    "ocean",
    "fire",
    "matrix",
    "ice",
    "sunset",
]


def make_color(
    t: int,
    r: int,
    g: int,
    b: int,
    fmt: int = 0,
) -> int:
    """Build a 32-bit color value.

    Args:
        t: Transparency/alpha channel.
        r: Red channel.
        g: Green channel.
        b: Blue channel.
        fmt: MLX color format.

    Returns:
        Packed 32-bit integer color.
    """

    if fmt == 0:  # B8G8R8A8

        return (
            (b << 24)
            |
            (g << 16)
            |
            (r << 8)
            |
            t
        )

    # A8R8G8B8
    return (
        (t << 24)
        |
        (r << 16)
        |
        (g << 8)
        |
        b
    )


themes: Dict[ThemeName, MazeTheme] = {

    "red": MazeTheme(
        make_color(255, 147, 22, 33),
        make_color(255, 255, 226, 209),
        make_color(255, 243, 183, 174),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "green": MazeTheme(
        make_color(255, 74, 102, 68),
        make_color(255, 215, 218, 179),
        make_color(255, 159, 170, 116),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "pink": MazeTheme(
        make_color(255, 255, 131, 175),
        make_color(255, 251, 217, 229),
        make_color(255, 250, 170, 201),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "blue": MazeTheme(
        make_color(255, 8, 61, 119),
        make_color(255, 171, 210, 250),
        make_color(255, 118, 146, 255),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "red-black": MazeTheme(
        make_color(255, 52, 52, 52),
        make_color(255, 247, 255, 247),
        make_color(255, 170, 30, 61),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "purple": MazeTheme(
        make_color(255, 102, 16, 102),
        make_color(255, 194, 156, 228),
        make_color(255, 149, 112, 198),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "yellow-orange": MazeTheme(
        make_color(255, 249, 146, 86),
        make_color(255, 251, 241, 228),
        make_color(255, 251, 222, 156),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "candy": MazeTheme(
        make_color(255, 112, 193, 225),
        make_color(255, 251, 241, 131),
        make_color(255, 250, 164, 181),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "flower": MazeTheme(
        make_color(255, 217, 117, 139),
        make_color(255, 255, 194, 190),
        make_color(255, 173, 182, 128),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "coffee": MazeTheme(
        make_color(255, 66, 39, 24),
        make_color(255, 241, 218, 174),
        make_color(255, 165, 103, 52),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "light_blue": MazeTheme(
        make_color(255, 155, 210, 238),
        make_color(255, 233, 249, 251),
        make_color(255, 207, 233, 247),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "mint": MazeTheme(
        make_color(255, 155, 231, 173),
        make_color(255, 242, 253, 247),
        make_color(255, 214, 248, 230),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "ocean": MazeTheme(
        make_color(255, 0, 40, 90),
        make_color(255, 220, 240, 255),
        make_color(255, 0, 180, 255),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "fire": MazeTheme(
        make_color(255, 120, 10, 10),
        make_color(255, 255, 230, 180),
        make_color(255, 255, 120, 0),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "matrix": MazeTheme(
        make_color(255, 0, 20, 0),
        make_color(255, 180, 255, 180),
        make_color(255, 0, 255, 0),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "ice": MazeTheme(
        make_color(255, 120, 170, 220),
        make_color(255, 255, 255, 255),
        make_color(255, 180, 240, 255),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),

    "sunset": MazeTheme(
        make_color(255, 120, 40, 90),
        make_color(255, 255, 240, 200),
        make_color(255, 255, 120, 120),
        make_color(255, 0, 255, 0),   # entry
        make_color(255, 255, 0, 0),   # exit
    ),
}
