*This project has been created as part of the 42 curriculum by <nkilosan>, <ignmarti>.*

# a_maze_ing

## Description

a_maze_ing is a Python application that generates and solves rectangular mazes using Recursive Backtracking algo. The project supports both perfect **perfect** and **non-perfect** mazes, configurable maze generation through a configuration file, hexadecimal maze encoding, and an interactive terminal visualization.

This project emphasizes:

- Algorithm design and optimization
- Data structure implementation
- Clean modular architecture
- **ANITHING ELSE**?

---

# Project Goals

- Generate rectangular mazes of any size.
- Generate **perfect** mazes (exactly one path between any two cells).
- Generate **imperfect** mazes (additional loops can be added).
- Configurable through a text configuration file.
- Optional random seed for reproducible mazes.
- Automatic maze solving.
- Interactive terminal visualization.
- Export maze data in hexadecimal format.

---

# Project Structure

.
├── a_maze_ing.py
├── config.txt
├── pyproject.toml
├── README.md
├── maze_generator/
│   ├── generator.py
│   ├── cell.py
│   ├── config.py
│   ├── hex.py
│   ├── maze_display.py
│   ├── validator_3x3.py
│   └── __init__.py

---

# Architecture Overview

The project is divided into the following main components:

1. **Config & Reading**
   - Set up all necessary inputs such as grid size, start coord...
   - Read config.txt file

2. **Parsing & Validation**
   - Input check
   - Error detection
   - Maze integrity validation

3. **Maze Generation**
   - DFS algorithm implementation
   - Make sure is capable of non-perfect mazes

4. **Solving Engine**
   - BFS: finds the shortest path between start-end
   - Leaves a trace of path-steps taken

5. **Rendering**
   - Shows generated maze on terminal using ASCII.
   - Shows solution by highlighting the path.
   - Allows the user to select whichever color they want.

6. **Packaging**
   - Wraps up generator file and names it as mazegen.
   - It also turns it into a wheel file extension.

---

# Algorithm Selection & Justification

The following algorithms has been selected:
   - DFS
   - BFS

Maze generation is based on the **Recursive Backtracking** algorithm (Depth-First Search).

Steps:

1. Start from the entrance cell.
2. Mark the current cell as visited.
3. Randomly choose an unvisited neighbour.
4. Remove the wall between both cells.
5. Move to the neighbour.
6. Repeat until every cell has been visited.
7. Backtrack whenever no unvisited neighbours remain.

Maze solving is performed using the Breadth-First Search (BFS) algorithm to find the shortest path from the entrance to the exit.

As we looked up on internet we found out DFS is normaly used in maze-related 
projects as it reduces implementation complexity and directly maches how a maze works conceptually.

Steps:

1. Start from the entrance cell.
2. Enqueue the starting position.
3. Mark it as visited.
4. While the queue is not empty:
  - Dequeue the current cell.
  - Explore all valid unvisited neighbours.
  - Mark each neighbour as visited.
  - Store the parent of each cell to reconstruct the path.
  - Enqueue the neighbours.
5. Stop when the exit cell is reached.
6. Reconstruct the shortest path using parent pointers from exit to start.

Key property:

BFS guarantees the shortest path in an unweighted grid. Then BFS, allows as to find shortest path possible in case of non-perfect mazes implementation. It guarantees optimal solution.

---

# Instructions

## Installation

Clone the repository:

```bash
git clone <repository_url>
cd a_maze_ing
```

Create a virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the project:

```bash
make install .
```

After installation, the command

```bash
make run
```

will be available.

Wrap generator into a wheel file

```bash
make build
```

---

## Usage

Generate a maze from a configuration file:

```bash
make run
```

or execute directly:

```bash
python3 a_maze_ing.py config.txt
```

Check both flake8 and mypy

```bash
make lint
```
---

## Configuration File

Configuration file contais all parameters needed by the program to work such as... :

```text
WIDTH=10
HEIGHT=8
START=0,0
END=9,7
PERFECT=true
SEED=42
OUTPUT_FILE=maze.txt
```

### Parameters

| Parameter | Description |
|------------|-------------|
| WIDTH | Maze width |
| HEIGHT | Maze height |
| START | Entrance coordinates (x,y) |
| END | Exit coordinates (x,y) |
| PERFECT | Generate a perfect maze (`true` or `false`) |
| SEED | Optional random seed |
| OUTPUT_FILE | Output filename |

---

# Resources & AI Usage

- [42 A_maze_ing Subject Documentation](https://projects.intra.42.fr/)
- [Packaging](https://towardsdev.com/python-packaging-pyproject-toml-50320189a06f)
- [DFS and BFS](https://medium.com/@mahmoudayache2/struggling-with-dfs-and-bfs-heres-the-ultimate-beginner-s-guide-38d94bb9267b)
- [Youtube Tutorial Explanation Video](https://www.youtube.com/watch?v=jZQ31-4_8KM)

**AI Usage:**

- Documentation structuring and formatting
- Clarification of algorithmic complexity
- Technical explanation refinement

All algorithm design, implementation, architecture, and validation were written and tested manually by the authors
