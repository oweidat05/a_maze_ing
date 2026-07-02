from typing import cast
import sys


def parse_config(
    filename: str
) -> dict[
    str,
    int | bool | str | tuple[int, int]
]:
    """Parse and validate the maze configuration file.

    This function:
    - reads configuration values from the file
    - converts values into proper Python types
    - validates required fields and coordinates
    - verifies that entry and exit locations are valid

    Args:
        filename: Name of the configuration file.

    Returns:
        A dictionary containing validated
        configuration values including maze
        dimensions, entry and exit coordinates,
        output file name, maze type, and
        optional random seed.

    Raises:
        SystemExit: If the configuration file
            cannot be opened, contains invalid
            formatting, is missing required
            configuration keys, or contains
            invalid coordinates.
    """

    values: dict[
        str,
        int | bool | str | tuple[int, int]
    ] = {}

    try:

        with open(filename, "r") as config:

            for line in config:

                # because lines in files
                # are stored with newlines
                line = line.strip()

                if line.startswith("#") or line == "":
                    continue

                if "=" not in line:
                    raise ValueError(
                        f"Invalid line format: {line}"
                    )

                key, raw_value = line.split("=")

                # to remove any whitespaces
                key = key.strip()

                # to remove any whitespaces
                raw_value = raw_value.strip()

                if key == "WIDTH" or key == "HEIGHT":

                    number = int(raw_value)

                    if number <= 0:

                        raise ValueError(
                            f"{key} must be greater than 0"
                        )

                    values[key] = number

                elif key == "ENTRY" or key == "EXIT":

                    x, y = raw_value.split(",")

                    values[key] = (
                        int(x),
                        int(y)
                    )

                elif key == "PERFECT":

                    if raw_value not in [
                        "True",
                        "False"
                    ]:

                        raise ValueError(
                            "PERFECT must be True or False"
                        )

                    # a comparison expression,
                    # will return true or false
                    # based on the comparison.
                    values[key] = (
                        raw_value == "True"
                    )

                elif key == "SEED":

                    values[key] = int(raw_value)

                else:

                    values[key] = raw_value

    except FileNotFoundError:

        print(f"Error: File '{filename}' not found.")

        sys.exit(1)

    # handles conversion errors
    # ex: int("abc")
    except ValueError as error:

        print(f"Error in config file: {error}")

        sys.exit(1)

    # all mandatory config keys
    required_keys: list[str] = [
        "WIDTH",
        "HEIGHT",
        "ENTRY",
        "EXIT",
        "OUTPUT_FILE",
        "PERFECT"
    ]

    for key in required_keys:

        # checks for missing keys
        if key not in values:

            print(
                f"Error: Missing required key '{key}'"
            )

            sys.exit(1)

    width: int = cast(
        int,
        values["WIDTH"]
    )

    height: int = cast(
        int,
        values["HEIGHT"]
    )

    entry: tuple[int, int] = cast(
        tuple[int, int],
        values["ENTRY"]
    )

    exit_: tuple[int, int] = cast(
        tuple[int, int],
        values["EXIT"]
    )

    entry_x, entry_y = entry
    exit_x, exit_y = exit_

    if (
        entry_x < 0
        or
        entry_x >= width
        or
        entry_y < 0
        or
        entry_y >= height
    ):

        print(
            "Error: ENTRY coordinates "
            "are outside maze bounds."
        )

        sys.exit(1)

    if (
        exit_x < 0
        or
        exit_x >= width
        or
        exit_y < 0
        or
        exit_y >= height
    ):

        print(
            "Error: EXIT coordinates "
            "are outside maze bounds."
        )

        sys.exit(1)

    if values["ENTRY"] == values["EXIT"]:

        print(
            "Error: ENTRY and EXIT "
            "cannot be the same."
        )

        sys.exit(1)

    return values
