from typing import Optional
from maze_generator.cell import Cell


class Validator3x3:
    """
    Validates that a maze does NOT contain any fully-open 3x3 area,
    excluding the reserved 42 pattern bounding box.
    """

    def __init__(
        self,
        grid: list[list[Cell]],
        pattern_bbox: Optional[tuple[int, int, int, int]] = None,
    ) -> None:
        """
        Args:
            grid: 2D list of Cell objects representing the maze.
            pattern_bbox: Optional bounding box (x0, y0, x1, y1)
                          that defines the reserved 42 pattern area.
        """
        self.grid = grid
        self.pattern_bbox = pattern_bbox
        self.height = len(grid)
        self.width = len(grid[0]) if self.height > 0 else 0

    # -------------------------
    # PUBLIC API
    # -------------------------

    def is_valid(self) -> bool:
        """
        Checks whether the maze satisfies the 3x3 constraint rule.

        Returns:
            True if no invalid 3x3 fully-open area exists,
            False otherwise.
        """
        return not self._has_3x3_open_area()

    # -------------------------
    # CORE VALIDATION
    # -------------------------

    def _has_3x3_open_area(self) -> bool:
        """
        Scans the entire grid for invalid 3x3 fully-open regions.

        Returns:
            True if at least one invalid 3x3 area is found.
        """

        for y in range(self.height - 2):
            for x in range(self.width - 2):

                # Skip regions overlapping the 42 pattern area
                if self._overlaps_pattern(x, y):
                    continue

                if self._is_fully_open_3x3(x, y):
                    return True

        return False

    # -------------------------
    # PATTERN EXCLUSION LOGIC
    # -------------------------

    def _overlaps_pattern(self, x: int, y: int) -> bool:
        """
        Determines whether a 3x3 window overlaps the 42 pattern area.

        Args:
            x: Top-left x coordinate of the 3x3 window.
            y: Top-left y coordinate of the 3x3 window.

        Returns:
            True if the window intersects the pattern bounding box.
        """

        if not self.pattern_bbox:
            return False

        x0, y0, x1, y1 = self.pattern_bbox

        return not (
            x + 2 < x0 or
            x > x1 or
            y + 2 < y0 or
            y > y1
        )

    # -------------------------
    # 3x3 STRUCTURE CHECK
    # -------------------------

    def _is_fully_open_3x3(self, x: int, y: int) -> bool:
        """
        Checks whether all internal connections inside a 3x3 block are open.

        A valid 3x3 open area means:
        every adjacent pair of cells inside the block is connected.

        Args:
            x: Top-left x coordinate of the 3x3 block.
            y: Top-left y coordinate of the 3x3 block.

        Returns:
            True if the 3x3 region is fully open.
        """

        block = [
            self.grid[y + dy][x + dx]
            for dy in range(3)
            for dx in range(3)
        ]

        for i in range(3):
            for j in range(3):
                cell = block[i * 3 + j]

                # Check right connection
                if j < 2:
                    if self._blocked(cell, block[i * 3 + j + 1]):
                        return False

                # Check bottom connection
                if i < 2:
                    if self._blocked(cell, block[(i + 1) * 3 + j]):
                        return False

        return True

    # -------------------------
    # WALL CHECK HELPER
    # -------------------------

    def _blocked(self, a: Cell, b: Cell) -> bool:
        """
        Determines whether two adjacent cells are separated by a wall.

        Args:
            a: Current cell.
            b: Neighboring cell.

        Returns:
            True if movement between cells is blocked by a wall.
        """

        dx = b.x - a.x
        dy = b.y - a.y

        if dx == 1:
            return a.east
        if dx == -1:
            return a.west
        if dy == 1:
            return a.south
        if dy == -1:
            return a.north

        return True
