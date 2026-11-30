import random
from collections import deque
from typing import Optional
from maze_generator.cell import Cell
from maze_generator.validator_3x3 import Validator3x3


PATTERN_42 = [
    [1, 0, 1, 0, 1, 1, 1],
    [1, 0, 1, 0, 0, 0, 1],
    [1, 1, 1, 0, 1, 1, 0],
    [0, 0, 1, 0, 1, 0, 0],
    [0, 0, 1, 0, 1, 1, 1],
]


class MazeGenerator:
    """
    Depth-First Search (DFS) based perfect maze generator.

    Optionally embeds a fixed 42 pattern inside the maze.
    """

    directions: dict[str, tuple[int, int]] = {
        "N": (0, -1),
        "E": (1, 0),
        "W": (-1, 0),
        "S": (0, 1),
    }

    def __init__(
        self,
        width: int,
        height: int,
        start: tuple[int, int],
        end: tuple[int, int],
        seed: Optional[int] = None,
        perfect: bool = True,
    ) -> None:
        """
        Initialize maze generator.

        Args:
            width: Maze width.
            height: Maze height.
            start: Starting coordinate (x, y).
            end: Ending coordinate (x, y).
            seed: Optional random seed.
            perfect: If True, ensures perfect maze constraints.
        """
        self.width = width
        self.height = height
        self.start = start
        self.end = end
        self.seed = seed
        self.perfect = perfect

        self.grid: list[list[Cell]] = self._create_grid()

        self.pattern_bbox: tuple[int, int, int, int] | None = None
        self.origin_42: tuple[int, int] | None = None

    def _create_grid(self) -> list[list[Cell]]:
        """Create an empty grid of cells."""
        return [[Cell(x, y) for x in range(self.width)]
                for y in range(self.height)]

    def _reset(self) -> None:
        """Reset maze state before generation."""
        self.grid = self._create_grid()
        self.pattern_bbox = None
        self.origin_42 = None

    def get_neighbors(self, x: int, y: int) -> list[tuple[Cell, str]]:
        """
        Return unvisited neighbors of a cell.

        Returns:
            List of (Cell, direction) pairs.
        """
        result: list[tuple[Cell, str]] = []

        for direction, (dx, dy) in self.directions.items():
            nx, ny = x + dx, y + dy

            if 0 <= nx < self.width and 0 <= ny < self.height:
                neighbor = self.grid[ny][nx]
                if not neighbor.visited:
                    result.append((neighbor, direction))

        return result

    def _embed_42(self) -> None:
        """
        Embed the 42 pattern inside the maze grid by marking cells as visited.
        """
        pat_h = len(PATTERN_42)
        pat_w = len(PATTERN_42[0])

        if self.height < pat_h + 4 or self.width < pat_w + 4:
            return

        ox = random.randint(2, self.width - pat_w - 2)
        oy = random.randint(2, self.height - pat_h - 2)

        self.origin_42 = (ox, oy)
        self.pattern_bbox = (ox, oy, ox + pat_w - 1, oy + pat_h - 1)

        for dy in range(pat_h):
            for dx in range(pat_w):
                if PATTERN_42[dy][dx] == 1:
                    cell = self.grid[oy + dy][ox + dx]
                    cell.visited = True
                    cell.is_42 = True

    def _in_pattern(self, x: int, y: int) -> bool:
        """
        Check whether a coordinate lies inside the 42 pattern area.
        """
        bbox = self.pattern_bbox
        if bbox is None:
            return False

        x0, y0, x1, y1 = bbox
        return x0 <= x <= x1 and y0 <= y <= y1

    def _add_loops(self) -> None:
        """
        Remove extra walls to create loops (imperfect maze)
        """
        opposite = {"N": "S", "S": "N", "E": "W", "W": "E"}

        num_loops = (self.width * self.height) // 5

        for _ in range(num_loops):
            x = random.randint(0, self.width - 2)
            y = random.randint(0, self.height - 2)

            cell = self.grid[y][x]

            if cell.is_42:
                continue

            direction = random.choice(["N", "E", "S", "W"])
            dx, dy = self.directions[direction]

            nx, ny = x + dx, y + dy

            if not (0 <= nx < self.width and 0 <= ny < self.height):
                continue

            neighbor = self.grid[ny][nx]

            if neighbor.is_42:
                continue

            cell.remove_wall(direction)
            neighbor.remove_wall(opposite[direction])

    def generate(self) -> list[list[Cell]]:
        """
        Generate a perfect maze using DFS backtracking.

        Returns:
            2D grid of generated cells.
        """
        self._reset()

        if self.seed is not None:
            random.seed(self.seed)

        self._embed_42()

        sx, sy = self.start
        current = self.grid[sy][sx]
        current.visited = True

        stack: list[Cell] = []
        x, y = sx, sy

        opposite = {"N": "S", "S": "N", "E": "W", "W": "E"}

        while True:
            neighbors = self.get_neighbors(x, y)

            if neighbors:
                nxt, direction = random.choice(neighbors)

                current.remove_wall(direction)
                nxt.remove_wall(opposite[direction])

                nxt.visited = True
                stack.append(current)

                current = nxt
                x, y = current.x, current.y

            elif stack:
                current = stack.pop()
                x, y = current.x, current.y

            else:
                break

        if not self.perfect:
            self._add_loops()

        validator = Validator3x3(self.grid, self.pattern_bbox)

        if self.perfect and not validator.is_valid():
            return self.generate()

        return self.grid

    def get_solution(self) -> list[tuple[int, int]]:
        """
        Solve maze using BFS and return shortest path.

        Returns:
            List of coordinates from start to end.
        """
        wall_attr = {"N": "north", "E": "east", "S": "south", "W": "west"}

        sx, sy = self.start
        ex, ey = self.end

        q: deque[tuple[int, int]] = deque([(sx, sy)])
        came_from: dict[tuple[int, int], Optional[tuple[int, int]]] = {
            (sx, sy): None
        }

        while q:
            x, y = q.popleft()

            if (x, y) == (ex, ey):
                break

            cell = self.grid[y][x]

            for d, (dx, dy) in self.directions.items():
                nx, ny = x + dx, y + dy

                if not (0 <= nx < self.width and 0 <= ny < self.height):
                    continue

                if getattr(cell, wall_attr[d]):
                    continue

                if (nx, ny) not in came_from:
                    came_from[(nx, ny)] = (x, y)
                    q.append((nx, ny))

        path: list[tuple[int, int]] = []
        cur: Optional[tuple[int, int]] = (ex, ey)

        while cur is not None:
            path.append(cur)
            cur = came_from.get(cur)

        path.reverse()

        return path if path and path[0] == (sx, sy) else []
