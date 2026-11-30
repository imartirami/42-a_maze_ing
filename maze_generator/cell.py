from dataclasses import dataclass


@dataclass
class Cell:
    x: int
    y: int

    north: bool = True
    east: bool = True
    south: bool = True
    west: bool = True

    visited: bool = False
    is_42: bool = False

    def remove_wall(self, direction: str) -> None:
        if direction == "N":
            self.north = False
        elif direction == "E":
            self.east = False
        elif direction == "S":
            self.south = False
        elif direction == "W":
            self.west = False
