"""
Main entry point for the maze generator application.
"""

import sys
import random
from pathlib import Path

from maze_generator.generator import MazeGenerator
from maze_generator.maze_display import MazeDisplay, COLOURS
from maze_generator.hex import to_file, coord_to_moves
from maze_generator.config import parse_config, MazeParams


# ─────────────────────────────
# MAZE CREATION
# ─────────────────────────────

def create_maze(params: MazeParams) -> MazeGenerator:
    return MazeGenerator(
        width=params["WIDTH"],
        height=params["HEIGHT"],
        start=params["START"],
        end=params["END"],
        seed=params["SEED"],
        perfect=params["PERFECT"],
    )


# ─────────────────────────────
# MAIN
# ─────────────────────────────

def main(config_path: str | None = None) -> None:
    if config_path is None:
        if len(sys.argv) != 2:
            print("Usage: python3 a_maze_ing.py config.txt")
            sys.exit(1)
        config_path = sys.argv[1]

    try:
        params: MazeParams = parse_config(config_path)
    except Exception as e:
        print(f"[config error] {e}")
        sys.exit(1)

    gen = create_maze(params)
    gen.generate()
    path = gen.get_solution()

    display = MazeDisplay(
        grid=gen.grid,
        width=params["WIDTH"],
        height=params["HEIGHT"],
        start=params["START"],
        end=params["END"],
        path=path,
    )

    config_dir = Path(config_path).resolve().parent
    output_path = config_dir / params["OUTPUT_FILE"]

    to_file(
        maze=gen,
        path=coord_to_moves(path),
        filename=str(output_path),
    )

    def regenerate(seed: int) -> None:
        new_params: MazeParams = {**params, "SEED": seed}

        new_gen = create_maze(new_params)
        new_gen.generate()

        display.grid = new_gen.grid
        display.path = new_gen.get_solution()
        display.show_path = False

        if not display._colour_locked:
            display.colour_42 = random.choice(list(COLOURS.keys()))

        display.render()

    if sys.stdout.isatty():
        display.run(regenerate_callback=regenerate)


if __name__ == "__main__":
    main()
