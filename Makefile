# =========================
# A-Maze-ing Makefile
# =========================

PYTHON = python3
PIP = python3 -m pip
SRC = a_maze_ing.py
CONFIG = config.txt
DIST = dist

.PHONY: install build run debug clean lint lint-strict

# -------------------------
# Install dependencies
# -------------------------
install:
	$(PIP) install --upgrade pip setuptools wheel build flake8 mypy

# -------------------------
# Build package (.whl + .tar.gz)
# -------------------------
build:
	rm -rf $(DIST)
	$(PYTHON) -m build

# -------------------------
# Run program
# -------------------------
run:
	$(PYTHON) $(SRC) $(CONFIG)

# -------------------------
# Debug mode
# -------------------------
debug:
	$(PYTHON) -m pdb $(SRC) $(CONFIG)

# -------------------------
# Clean project
# -------------------------
clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -name "*.pyc" -delete
	rm -rf build dist *.egg-info
	rm a_maze_ing.txt

# -------------------------
# Lint
# -------------------------
lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs

# -------------------------
# Strict lint (optional)
# -------------------------
lint-strict:
	flake8 .
	mypy . --strict
