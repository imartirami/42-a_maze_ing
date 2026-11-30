"""
maze_display.py — Terminal ASCII display for A-Maze-ing
Plug-and-play: works with a 2D grid of Cell objects (True = wall closed).
"""

import sys
import os
import random
from typing import Optional, Callable

from maze_generator.cell import Cell

random.seed()

# ── Colours ──────────────────────────────────────────────────────────────────

COLOURS: dict[str, str] = {
    "white":   "\033[97m",
    "red":     "\033[91m",
    "green":   "\033[92m",
    "yellow":  "\033[93m",
    "blue":    "\033[94m",
    "magenta": "\033[95m",
    "cyan":    "\033[96m",
}

RESET = "\033[0m"
BOLD = "\033[1m"

DEFAULT_WALL_COLOUR = "green"
DEFAULT_PATH_COLOUR = "yellow"
DEFAULT_ENTRY_COLOUR = "white"
DEFAULT_EXIT_COLOUR = "red"

RegenerateCallback = Callable[[int], None]


# ── Renderer ─────────────────────────────────────────────────

class MazeDisplay:
    """ASCII terminal renderer for the maze."""

    def __init__(
        self,
        grid: list[list[Cell]],
        width: int,
        height: int,
        start: tuple[int, int],
        end: tuple[int, int],
        path: Optional[list[tuple[int, int]]] = None,
        wall_colour: str = DEFAULT_WALL_COLOUR,
        colour_42: str = "white",
    ) -> None:
        self.grid = grid
        self.width = width
        self.height = height
        self.start = start
        self.end = end
        self.path = path or []

        self.show_path = False
        self.wall_colour = wall_colour
        self.colour_42 = colour_42
        self._colour_locked: bool = False

        self._path_set: set[tuple[int, int]] = set()

    # ── internal helpers ────────────────────────────────────────

    def _colour(self, name: str, text: str) -> str:
        """Wrap text in an ANSI colour code."""
        code = COLOURS.get(name, "")
        return f"{code}{text}{RESET}" if code else text

    def _cell(self, x: int, y: int) -> Cell:
        """Return the Cell object at (x, y)."""
        return self.grid[y][x]

    def _on_path(self, x: int, y: int) -> bool:
        """Return True if (x, y) is part of the solution path."""
        return self.show_path and (x, y) in self._path_set

    # ── rendering ────────────────────────────────────────────────

    def _render(self) -> str:
        """Build the full ASCII maze as a string."""
        self._path_set = set(self.path)
        lines: list[str] = []

        wall = self._colour(self.wall_colour, "\u2588")
        space = " "

        for y in range(self.height):
            top = ""
            for x in range(self.width):
                top += wall
                top += wall if self._cell(x, y).north else space
            top += wall
            lines.append(top)

            mid = ""
            for x in range(self.width):
                mid += wall if self._cell(x, y).west else space

                if (x, y) == self.start:
                    mid += self._colour(DEFAULT_ENTRY_COLOUR, "S")
                elif (x, y) == self.end:
                    mid += self._colour(DEFAULT_EXIT_COLOUR, "E")
                elif self._cell(x, y).is_42:
                    mid += self._colour(self.colour_42, "\u2588")
                elif self._on_path(x, y):
                    mid += self._colour(DEFAULT_PATH_COLOUR, "\u00b7")
                else:
                    mid += space

            mid += wall
            lines.append(mid)

        bot = ""
        for x in range(self.width):
            bot += wall
            bot += wall if self._cell(x, self.height - 1).south else space
        bot += wall
        lines.append(bot)

        return "\n".join(lines)

    # ── menu ─────────────────────────────────────────────────────

    def _print_menu(self) -> None:
        """Print the interactive numbered menu."""
        path_label = "Hide path" if self.show_path else "Show path"
        colours = ", ".join(COLOURS.keys())

        print(f"\n{'─' * 42}")
        print(f"  {BOLD}1{RESET}  Regenerate maze")
        print(f"  {BOLD}2{RESET}  {path_label}")
        print(f"  {BOLD}3{RESET}  Change wall colour  "
              f"(current: {self._colour(self.wall_colour, self.wall_colour)})")
        print(f"  {BOLD}4{RESET}  Change 42 colour    "
              f"(current: {self._colour(self.colour_42, self.colour_42)})")
        print(f"  {BOLD}0{RESET}  Quit")
        print(f"{'─' * 42}")
        print(f"  Available colours: {colours}")

    # ── public API ──────────────────────────────────────────────

    def render(self) -> None:
        """Clear the screen and print the maze once."""
        os.system("clear")
        print(self._render())
        self._print_menu()

    def run(self, regenerate_callback: Optional[RegenerateCallback]
            = None) -> None:
        """
        Interactive loop.

        Args:
            regenerate_callback:
                Function receiving a seed (int) used to regenerate the maze.
        """
        self.render()
        if self.width < 10 or self.height < 9:
            print("The maze is too small to show 42 patter")

        while True:
            try:
                choice = input("\n> ").strip()
            except (KeyboardInterrupt, EOFError):
                print("\nBye!")
                sys.exit(0)

            if choice == "0":
                print("Bye!")
                sys.exit(0)

            elif choice == "1":
                if regenerate_callback:
                    new_seed = random.randint(0, 999999)
                    print(f"  → New seed: {new_seed}")
                    regenerate_callback(new_seed)
                else:
                    print("No regeneration callback provided.")

            elif choice == "2":
                if not self.path:
                    print("No path available.")
                else:
                    self.show_path = not self.show_path
                    self.render()

            elif choice == "3":
                print(f"Available colours: {', '.join(COLOURS.keys())}")
                new_colour = input("Choose: ").strip().lower()
                if new_colour in COLOURS:
                    self.wall_colour = new_colour
                    self.render()
                else:
                    print(f"Unknown colour '{new_colour}'")

            elif choice == "4":
                print(f"Available colours: {', '.join(COLOURS.keys())}")
                new_colour = input("Choose: ").strip().lower()
                if new_colour in COLOURS:
                    self.colour_42 = new_colour
                    self._colour_locked = True
                    self.render()
                else:
                    print(f"Unknown colour '{new_colour}'")

            else:
                print("Unknown command. Choose 0-4.")
