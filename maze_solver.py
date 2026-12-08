DIRECTIONS = {"U": (-1, 0), "R": (0, 1), "D": (1, 0), "L": (0, -1)}

DEFAULT_MAZE = """
#####################
#S..#.....#.......#.#
###.#.#####.###.#.#.#
#.#.#...#...#...#.#.#
#.#.#.#.#.###.###.#.#
#.#.#.#.#.#.#.#.....#
#.#.#.#.#.#.#.#######
#.#.#.#.#...#.#.....#
#.#.###.###.#.#.###.#
#.#.#.....#.#.....#.#
#.#.#.#####.#######.#
#...#.......#.......#
#.###########.#####.#
#.............#....E#
#####################
"""


class Stack:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("Stack capacity must be at least 1.")
        self.capacity = capacity
        self.items = [None] * capacity
        self.top = -1

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == self.capacity - 1

    def size(self):
        return self.top + 1

    def push(self, item):
        if self.is_full():
            raise OverflowError("The stack is full.")
        self.top += 1
        self.items[self.top] = item

    def pop(self):
        if self.is_empty():
            raise IndexError("The stack is empty.")
        item = self.items[self.top]
        self.items[self.top] = None
        self.top -= 1
        return item

    def peek(self):
        if self.is_empty():
            raise IndexError("The stack is empty.")
        return self.items[self.top]

    def search(self, item):
        for i in range(self.top + 1):
            if self.items[i] == item:
                return i
        return -1

    def to_list(self):
        return [self.items[i] for i in range(self.top + 1)]

    def clear(self):
        while not self.is_empty():
            self.pop()


def parse_maze(text):
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    if not lines:
        raise ValueError("The maze is empty.")
    width = len(lines[0])
    for line in lines:
        if len(line) != width:
            raise ValueError("Every maze row must have the same length.")
        for ch in line:
            if ch not in "#.SE":
                raise ValueError("Invalid character '" + ch + "'. Use only # . S E")
    grid = [list(line) for line in lines]
    starts = [(r, c) for r in range(len(grid)) for c in range(width) if grid[r][c] == "S"]
    ends = [(r, c) for r in range(len(grid)) for c in range(width) if grid[r][c] == "E"]
    if len(starts) != 1 or len(ends) != 1:
        raise ValueError("The maze needs exactly one 'S' and exactly one 'E'.")
    return grid, starts[0], ends[0]


def is_open(grid, r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[r]) and grid[r][c] != "#"


def solve(grid, start, end):
    stack = Stack(len(grid) * len(grid[0]))
    stack.push(start)
    visited = {start}
    pushes, backtracks = 1, 0

    while not stack.is_empty():
        r, c = stack.peek()
        if (r, c) == end:
            stats = {"pushes": pushes, "backtracks": backtracks, "visited": len(visited)}
            return stack.to_list(), stats

        moved = False
        for dr, dc in DIRECTIONS.values():
            nr, nc = r + dr, c + dc
            if is_open(grid, nr, nc) and (nr, nc) not in visited:
                visited.add((nr, nc))
                stack.push((nr, nc))
                pushes += 1
                moved = True
                break
        if not moved:
            stack.pop()
            backtracks += 1

    return None, {"pushes": pushes, "backtracks": backtracks, "visited": len(visited)}


def render(grid, cells, start, end):
    out = [row[:] for row in grid]
    for r, c in cells:
        if (r, c) not in (start, end):
            out[r][c] = "*"
    if cells and cells[-1] not in (start, end):
        r, c = cells[-1]
        out[r][c] = "@"
    return "\n".join("".join(row) for row in out)


class MazeWalk:
    def __init__(self, text):
        self.grid, self.start, self.end = parse_maze(text)
        self.stack = Stack(len(self.grid) * len(self.grid[0]))

    def begin(self):
        self.stack.clear()
        self.stack.push(self.start)

    def move(self, key):
        key = key.strip().upper()
        if key not in DIRECTIONS:
            raise ValueError("Invalid direction. Enter U, R, D or L.")
        r, c = self.stack.peek()
        dr, dc = DIRECTIONS[key]
        nr, nc = r + dr, c + dc
        if not is_open(self.grid, nr, nc):
            raise ValueError("Blocked: that cell is a wall or outside the maze.")
        if self.stack.search((nr, nc)) != -1:
            raise ValueError("That cell is already on your path.")
        self.stack.push((nr, nc))
        return (nr, nc)

    def undo(self):
        return self.stack.pop()

    def current(self):
        return self.stack.peek()

    def path(self):
        if self.stack.is_empty():
            raise IndexError("The stack is empty.")
        return self.stack.to_list()

    def search(self, r, c):
        if self.stack.is_empty():
            raise IndexError("The stack is empty.")
        return self.stack.search((r, c))

    def reached_end(self):
        return not self.stack.is_empty() and self.stack.peek() == self.end

    def auto_solve(self):
        path, stats = solve(self.grid, self.start, self.end)
        self.stack.clear()
        if path is not None:
            for cell in path:
                self.stack.push(cell)
        return path, stats

    def render(self):
        return render(self.grid, self.stack.to_list(), self.start, self.end)
