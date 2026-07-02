from typing import cast

from parser import parse_config
from maze_generator import MazeGenerator
from maze_solver import MazeSolver
from maze_exporter import MazeExporter
from maze_renderer import MazeRenderer

import sys


def main() -> None:
    """Run the maze generation application.

    This function:
    - validates command-line arguments
    - parses the configuration file
    - generates and solves the maze
    - exports the maze to a file
    - launches the graphical renderer

    Raises:
        SystemExit: If the command-line arguments
            are invalid or an unrecoverable error
            occurs during execution.
    """

    if len(sys.argv) != 2:
        print(
            "Did you mean: "
            "python3 a_maze_ing.py config.txt?"
        )
        sys.exit(1)

    config_file: str = sys.argv[1]

    try:

        config = parse_config(config_file)

        width: int = cast(
            int,
            config["WIDTH"]
        )

        height: int = cast(
            int,
            config["HEIGHT"]
        )

        entry: tuple[int, int] = cast(
            tuple[int, int],
            config["ENTRY"]
        )

        exit_: tuple[int, int] = cast(
            tuple[int, int],
            config["EXIT"]
        )

        seed: int | None = cast(
            int | None,
            config.get("SEED")
        )

        perfect: bool = cast(
            bool,
            config["PERFECT"]
        )

        output_file: str = cast(
            str,
            config["OUTPUT_FILE"]
        )

        generator = MazeGenerator(
            width,
            height,
            entry,
            exit_,
            seed,
            perfect=perfect
        )

        generator.generate()

        solver = MazeSolver(generator)

        solver.solve()

        exporter = MazeExporter(solver)

        content = exporter.export_maze()

        exporter.save_to_file(
            output_file,
            content
        )

        print("Maze exported successfully!")

        renderer = MazeRenderer(
            generator,
            solver
        )

        renderer.run()

    except Exception as error:
        print(error)
        sys.exit(1)


if __name__ == "__main__":
    main()
