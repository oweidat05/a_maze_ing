# *This activity has been created as part of the 42 curriculum by <login>mowaidat</login>, <login>nelali</login>.*

# A_maze_ing

## Description

A_maze_ing is a maze generation and solving project developed as part of the 42 curriculum.
The project generates mazes using a recursive Depth-First Search (DFS) backtracking algorithm, solves them using Breadth-First Search (BFS), exports them into a custom encoded format, and renders them graphically using MLX.

The project was designed with a modular and reusable architecture where each component has a single clear responsibility:

* Parsing and validating configuration files
* Maze generation
* Maze solving
* Maze exporting
* Graphical rendering using MLX

The generated maze can be:

* Randomly generated
* Deterministically reproduced using a SEED value
* Solved automatically using BFS shortest-path traversal
* Exported into a hexadecimal wall representation
* Visualized graphically using MLX

---

# Features

* Recursive DFS maze generation
* BFS shortest path solving
* Hexadecimal maze encoding
* Configurable maze dimensions and entry/exit points
* Optional deterministic generation using SEED
* MLX graphical rendering
* Custom pixel rendering system using image buffers
* Modular architecture with reusable classes
* Config validation and error handling

---

# Architecture Overview

## cell.py

Represents a single maze cell.

Each cell contains:

* Coordinates (`x`, `y`)
* Four walls:

  * north
  * east
  * south
  * west
* A visited flag used during:

  * maze generation
  * maze solving

---

## parser.py

Responsible for:

* Reading the configuration file
* Validating configuration values
* Converting values into proper Python types

Supported configuration values:

* WIDTH
* HEIGHT
* ENTRY
* EXIT
* OUTPUT_FILE
* PERFECT
* SEED

The parser also validates:

* Missing required keys
* Invalid numeric values
* Invalid coordinates
* Invalid boolean values
* Entry/Exit bounds
* Entry and exit overlap

---

## maze_generator.py

Responsible for:

* Creating the maze grid
* Neighbor retrieval
* Wall removal
* DFS recursive backtracking generation

The maze is stored as:

```python
self.maze[y][x]
```

Maze generation algorithm:

1. Mark current cell as visited
2. Retrieve unvisited neighbors
3. Randomly choose a neighbor
4. Remove walls between cells
5. Recursively continue DFS
6. Backtrack automatically through recursion

---

## maze_solver.py

Responsible for:

* Solving the maze
* BFS shortest-path traversal
* Parent tracking
* Path reconstruction
* Direction generation

The solver guarantees the shortest path because BFS explores the maze layer by layer using a FIFO queue.

Generated solution directions use:

* N → North
* E → East
* S → South
* W → West

---

## maze_exporter.py

Responsible for:

* Encoding cells into hexadecimal values
* Exporting maze metadata
* Saving the final maze into a file

Wall encoding values:

| Wall  | Value |
| ----- | ----- |
| North | 1     |
| East  | 2     |
| South | 4     |
| West  | 8     |

Example:

```txt
North + South + West
1 + 4 + 8 = 13
13 -> D
```

---

## maze_renderer.py

Responsible for:

* Initializing MLX
* Creating the rendering window
* Managing image buffers
* Pixel drawing
* Line drawing
* Maze rendering
* Rendering the 42 pattern
* Handling user interactions
* Keyboard interruption handling

The renderer uses:

* Custom `put_pixel()` implementation
* MLX image buffers
* Horizontal and vertical line rendering
* Cell-based rendering

---

# Configuration File Format

Example configuration file:

```txt
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
OUTPUT_FILE=maze.txt
PERFECT=True
SEED=42
```

## Configuration Fields

| Key         | Description                 |
| ----------- | --------------------------- |
| WIDTH       | Maze width                  |
| HEIGHT      | Maze height                 |
| ENTRY       | Entry coordinates           |
| EXIT        | Exit coordinates            |
| OUTPUT_FILE | Exported maze file name     |
| PERFECT     | Whether the maze is perfect |
| SEED        | Optional deterministic seed |

---

# Why We Chose DFS Recursive Backtracking

We chose recursive DFS backtracking because:

* It is simple and efficient
* It produces visually interesting mazes
* It naturally supports recursion-based backtracking
* It guarantees connectivity between all cells
* It is memory efficient compared to some alternatives
* It integrates well with wall-based maze structures

Additionally, DFS recursive backtracking was well-suited for educational purposes because it helped us better understand:

* Recursion
* Stack-based traversal
* Backtracking behavior
* Neighbor exploration
* Graph traversal concepts

---

# Why We Chose BFS For Solving

We chose BFS because:

* It guarantees the shortest path
* It explores layer by layer
* It is easy to reconstruct paths using parent tracking
* It integrates naturally with queue-based traversal

The solver reconstructs the final path by tracing parent relationships from the exit cell back to the entry cell.

---

# Reusable Components

Several parts of the project were intentionally designed to be reusable:

## MazeGenerator

Can be reused independently for:

* Procedural generation systems
* Game map generation
* Pathfinding projects
* AI traversal experiments

---

## MazeSolver

Can solve any maze that follows the same wall-based structure.

The BFS implementation can also be reused for:

* Graph traversal
* Shortest-path systems
* Navigation systems

---

## MazeRenderer

The renderer was designed generically enough to support:

* Grid rendering
* Pixel rendering
* Line rendering
* Future animation systems

---

## Parser

The parser structure can be reused for:

* Config-driven applications
* Validation systems
* CLI tools

---

# Instructions

## Requirements

* Python 3
* MLX for Python
* Linux environment recommended

---

## Installation

Clone the repository:

```bash
git clone <repository_url>
cd A_maze_ing
```

Install dependencies:

```bash
make install
```

---

## Running The Project

Run the project:

```bash
python3 a_maze_ing.py config.txt
```

Or using Make:

```bash
make run
```

---

## Debugging

Run with Python debugger:

```bash
make debug
```

---

## Linting

Run flake8 + mypy:

```bash
make lint
```

Run stricter checks:

```bash
make lint-strict
```

---

## Cleaning Cache Files

```bash
make clean
```

---

# Rendering System

The project uses MLX image buffers instead of direct pixel rendering.

Rendering flow:

1. Create MLX session
2. Create window
3. Create image buffer
4. Access image memory directly
5. Draw pixels manually
6. Draw lines using repeated pixels
7. Draw maze walls cell-by-cell
8. Push image into the window
9. Start MLX event loop

The renderer uses a custom `put_pixel()` implementation for direct image buffer manipulation.

---

# 42 Pattern

The project includes rendering a dynamic 42 pattern using MLX.

The pattern:

* Appears inside the maze rendering
* Is drawn graphically using pixels/lines
* Adapts to rendering size constraints
* Disappears when the window becomes too small

---

# Error Handling

The project handles:

* Missing configuration files
* Invalid configuration values
* Invalid maze dimensions
* Invalid coordinates
* Invalid booleans
* Keyboard interruptions
* MLX initialization failures

---

# Team & Project Management

## Team Members

* nelali
* mowaidat

---

## Roles Distribution

### nelali

Worked on:

* Maze generation logic
* DFS implementation
* BFS maze solving
* Maze exporting
* MLX renderer implementation
* Parser validation
* Typing and linting compliance
* Documentation

---

### mowaidat

Worked on:

* Project structure planning
* Testing and debugging
* MLX rendering experimentation
* Config system discussions
* README organization
* Architecture discussions
* Validation testing
* General project support

---

## Tools Used

* Python 3
* MLX
* flake8
* mypy
* Git
* GitHub
* VSCode
* Linux/WSL

---

# Resources

## Documentation

* Python Official Documentation
* PEP 8 Style Guide
* PEP 257 Docstring Conventions
* MLX Documentation
* 42 Resources

---

## Algorithms & Concepts

* Depth-First Search (DFS)
* Breadth-First Search (BFS)
* Recursive Backtracking
* Queue-based traversal
* Graph traversal algorithms
* Path reconstruction
* Image buffer rendering

---

## AI Usage

AI tools were used for:

* Understanding MLX concepts
* Debugging issues
* Improving code structure
* Learning BFS/DFS concepts
* Understanding image buffer rendering
* Improving type hints and linting
* Generating documentation structure
* Reviewing architectural decisions

AI assistance was used as a learning and guidance tool, while all final implementation decisions, debugging, and integration were performed manually.

---

# Conclusion

A_maze_ing provided practical experience with:

* Algorithms
* Recursion
* Graph traversal
* Rendering systems
* Image buffers
* Software architecture
* Validation systems
* Documentation
* Type checking
* Project organization

The project combined algorithmic problem-solving with low-level graphical rendering, making it both technically challenging and educational.
