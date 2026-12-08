# Maze Solver (Backtracking)

A menu-driven Python program that solves a maze using a **stack of visited cells** and **backtracking**.
The stack is coded from scratch (array-based, fixed capacity); no library stack or deque is used.

## Maze format

| Symbol | Meaning |
|--------|---------|
| `#`    | wall |
| `.`    | open cell |
| `S`    | start (exactly one) |
| `E`    | end (exactly one) |

Cells are shown as (row, column), counting from 0 at the top-left.

## How to run

Requires Python 3.8 or newer. No extra packages.

    python maze_solver.py                 # built-in maze
    python maze_solver.py sample_maze.txt # your own maze file

## Menu operations

| Option | Operation | Stack action |
|--------|-----------|--------------|
| 1 | Display maze | none |
| 2 | Begin / reset walk | clear, then push S |
| 3 | Move U/R/D/L | push |
| 4 | Undo move (backtrack) | pop |
| 5 | Show current cell | peek |
| 6 | Display path | read the whole stack |
| 7 | Search a cell in the path | linear search |
| 8 | Auto-solve with backtracking | push / pop until E is found |
| 9 | Load maze from file | none |
| 0 | Exit | none |

## Input checks

- Invalid menu choice
- Invalid direction, wall or edge of the maze, or a cell already on the path
- Empty stack (move, undo, peek, display or search before beginning the walk)
- Full stack (push beyond capacity)
- Bad maze file: missing file, wrong characters, uneven rows, missing or repeated S/E
- Bad cell input when searching (needs two whole numbers)

## Tests

    python -m unittest -v

19 test cases cover the stack, the solver (including a maze with no path and the smallest maze),
the input checks and the menu. The expected output of each is written inside `test_maze_solver.py`.

## Files

- `maze_solver.py` - the program
- `test_maze_solver.py` - test cases
- `sample_maze.txt` - an example maze file
- `README.md` - this file
