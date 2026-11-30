"""
Configuration loader and parser for the maze generator.
"""

from typing import Optional, TypedDict
from pathlib import Path


# ─────────────────────────────
# CONFIG MODEL
# ─────────────────────────────

class MazeParams(TypedDict, total=False):
    WIDTH: int
    HEIGHT: int
    START: tuple[int, int]
    END: tuple[int, int]
    PERFECT: bool
    SEED: Optional[int]
    OUTPUT_FILE: str


REQUIRED_KEYS = {
    "WIDTH",
    "HEIGHT",
    "START",
    "END",
    "OUTPUT_FILE",
    "PERFECT",
}

RANDOM_SENTINEL = "RANDOM"


# ─────────────────────────────
# LOW-LEVEL PARSERS
# ─────────────────────────────

def parse_int(value: str, name: str) -> int:
    try:
        return int(value.strip())
    except ValueError:
        raise ValueError(f"{name} must be an integer")


def parse_bool(value: str, name: str) -> bool:
    v = value.strip().lower()
    if v in {"true", "1", "yes", "y"}:
        return True
    if v in {"false", "0", "no", "n"}:
        return False
    raise ValueError(f"{name} must be a boolean (true/false)")


def parse_coord(value: str, name: str) -> tuple[int, int]:
    parts = [p.strip() for p in value.split(",")]
    if len(parts) != 2:
        raise ValueError(f"{name} must have format x,y")

    try:
        return int(parts[0]), int(parts[1])
    except ValueError:
        raise ValueError(f"{name} must contain valid integers")


def parse_seed(value: str) -> Optional[int]:
    value = value.strip()
    if value.upper() == RANDOM_SENTINEL:
        return None
    return int(value)


# ─────────────────────────────
# FILE LOADER
# ─────────────────────────────

def read_config(filename: str) -> dict[str, str]:
    path = Path(filename)

    # 1. try as absolute / direct path
    if path.is_file():
        final_path = path
    else:
        # 2. try relative to current working directory
        final_path = Path.cwd() / filename

    # 3. last fallback: relative to test root (pytest-safe)
    if not final_path.is_file():
        final_path = Path.cwd().parent / filename

    if not final_path.is_file():
        raise FileNotFoundError(f"Config file not found: {filename}")

    config = {}

    with final_path.open() as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            key, value = map(str.strip, line.split("=", 1))
            config[key] = value

    return config

# ─────────────────────────────
# PUBLIC API (FIXED)
# ─────────────────────────────


def parse_config(config_or_path: str | dict[str, str]) -> MazeParams:

    if isinstance(config_or_path, str):
        config = read_config(config_or_path)
    else:
        config = config_or_path

    # parse values BUT KEEP ORIGINAL KEYS

    width = parse_int(config["WIDTH"], "WIDTH")
    height = parse_int(config["HEIGHT"], "HEIGHT")

    start = parse_coord(config["START"], "START")
    end = parse_coord(config["END"], "END")

    MAX_WIDTH = 200
    MAX_HEIGHT = 100

    if width > MAX_WIDTH or height > MAX_HEIGHT:
        raise ValueError(f"Width must be <= {MAX_WIDTH} and height must"
                         f"be <= {MAX_HEIGHT}")
    if start == end:
        raise ValueError("START and END cannot be the same")

    for name, (x, y) in [("START", start), ("END", end)]:
        if not (0 <= x < width and 0 <= y < height):
            raise ValueError(f"{name} out of bounds")

    return {
        "WIDTH": width,
        "HEIGHT": height,
        "START": start,
        "END": end,
        "PERFECT": parse_bool(config["PERFECT"], "PERFECT"),
        "SEED": parse_seed(config.get("SEED", "RANDOM")),
        "OUTPUT_FILE": config["OUTPUT_FILE"].strip(),
    }
