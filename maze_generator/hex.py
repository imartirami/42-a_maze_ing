from maze_generator.cell import Cell
from maze_generator.generator import MazeGenerator


def cells_to_hex(cell: "Cell") -> str:
    """
    Convert a maze cell's open walls into a hexadecimal character.

    Each direction is represented by a bit:
        North = 1
        East  = 2
        South = 4
        West  = 8

    The resulting bitmask is returned as an uppercase hexadecimal digit.

    Args:
        cell: The cell whose wall configuration will be encoded.

    Returns:
        A hexadecimal string representing the cell connections.
    """
    value = 0

    if cell.north:
        value |= 1
    if cell.east:
        value |= 2
    if cell.south:
        value |= 4
    if cell.west:
        value |= 8

    return f"{value:X}"


def to_file(maze: MazeGenerator, path: str, filename: str) -> None:
    """
    Save a maze and its solution path to a text file.

    The maze grid is written as hexadecimal values, one row per line.
    After the grid, the start position, end position, and solution path
    are written on separate lines.

    Args:
        maze: The maze instance to export.
        path: String representation of the solution path.
        filename: Name of the output file.

    Returns:
        None
    """
    with open(filename, "w", encoding="utf-8") as f:
        for y in maze.grid:
            for x in y:
                f.write(cells_to_hex(x))
            f.write("\n")
        f.write(
            f"\n{maze.start[0]},{maze.start[1]}"
            f"\n{maze.end[0]},{maze.end[1]}"
            f"\n{path}\n"
        )


def coord_to_moves(coord: list[tuple[int, int]]) -> str:
    """
    Convert a sequence of coordinates into movement directions.

    Consecutive coordinates are translated into cardinal directions:
        E = East
        S = South
        W = West
        N = North

    Args:
        coord: Ordered list of coordinates representing a path.

    Returns:
        A string containing the movement sequence.
    """
    moves = []

    for (x1, y1), (x2, y2) in zip(coord, coord[1:]):
        if x2 == x1 + 1:
            moves.append("E")
        elif y2 == y1 + 1:
            moves.append("S")
        elif x2 == x1 - 1:
            moves.append("W")
        elif y2 == y1 - 1:
            moves.append("N")

    return "".join(moves)
