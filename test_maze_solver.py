import io
import unittest
from unittest.mock import patch

import maze_solver
from maze_solver import MazeWalk, Stack, parse_maze, solve

SMALL = "S.E"
BLOCKED = "S#E"
SQUARE = "S..\n.#.\n..E"


def run_menu(inputs):
    buffer = io.StringIO()
    with patch("builtins.input", side_effect=inputs), patch("sys.stdout", buffer), \
            patch("sys.argv", ["maze_solver.py"]):
        maze_solver.main()
    return buffer.getvalue()


class StackTests(unittest.TestCase):
    def test_1_lifo_order(self):
        s = Stack(3)
        s.push("a")
        s.push("b")
        s.push("c")
        self.assertEqual([s.pop(), s.pop(), s.pop()], ["c", "b", "a"])

    def test_2_pop_empty_stack(self):
        with self.assertRaises(IndexError):
            Stack(2).pop()

    def test_3_push_full_stack(self):
        s = Stack(2)
        s.push(1)
        s.push(2)
        self.assertTrue(s.is_full())
        with self.assertRaises(OverflowError):
            s.push(3)

    def test_4_search_found_and_not_found(self):
        s = Stack(4)
        s.push((0, 0))
        s.push((0, 1))
        self.assertEqual(s.search((0, 1)), 1)
        self.assertEqual(s.search((5, 5)), -1)


class SolverTests(unittest.TestCase):
    def test_5_default_maze_solved(self):
        grid, start, end = parse_maze(maze_solver.DEFAULT_MAZE)
        path, stats = solve(grid, start, end)
        self.assertEqual(len(path) - 1, 38)
        self.assertEqual(stats["backtracks"], 96)
        self.assertEqual(path[0], start)
        self.assertEqual(path[-1], end)

    def test_6_no_path(self):
        grid, start, end = parse_maze(BLOCKED)
        path, stats = solve(grid, start, end)
        self.assertIsNone(path)

    def test_7_smallest_maze(self):
        grid, start, end = parse_maze(SMALL)
        path, stats = solve(grid, start, end)
        self.assertEqual(path, [(0, 0), (0, 1), (0, 2)])
        self.assertEqual(stats["backtracks"], 0)

    def test_8_open_square_has_shortest_length_four(self):
        grid, start, end = parse_maze(SQUARE)
        path, stats = solve(grid, start, end)
        self.assertEqual(len(path) - 1, 4)


class InputCheckTests(unittest.TestCase):
    def test_9_missing_exit(self):
        with self.assertRaises(ValueError):
            parse_maze("S..")

    def test_10_invalid_character(self):
        with self.assertRaises(ValueError):
            parse_maze("S.X")

    def test_11_uneven_rows(self):
        with self.assertRaises(ValueError):
            parse_maze("S..\n.E")

    def test_12_invalid_direction(self):
        walk = MazeWalk(SMALL)
        walk.begin()
        with self.assertRaises(ValueError):
            walk.move("X")

    def test_13_move_into_wall(self):
        walk = MazeWalk(BLOCKED)
        walk.begin()
        with self.assertRaises(ValueError):
            walk.move("R")

    def test_14_move_on_empty_stack(self):
        walk = MazeWalk(SMALL)
        with self.assertRaises(IndexError):
            walk.move("R")

    def test_15_undo_on_empty_stack(self):
        walk = MazeWalk(SMALL)
        with self.assertRaises(IndexError):
            walk.undo()


class MenuTests(unittest.TestCase):
    def test_16_invalid_menu_choice(self):
        output = run_menu(["abc", "0"])
        self.assertIn("Invalid choice. Enter a number from 0 to 9.", output)
        self.assertIn("Goodbye!", output)

    def test_17_empty_stack_message(self):
        output = run_menu(["4", "0"])
        self.assertIn("The stack is empty. Choose option 2", output)

    def test_18_manual_walk_and_undo(self):
        output = run_menu(["2", "3", "R", "5", "4", "5", "0"])
        self.assertIn("Moved to (1, 2)", output)
        self.assertIn("Current cell: (1, 2)", output)
        self.assertIn("Backtracked from (1, 2)", output)
        self.assertIn("Current cell: (1, 1)", output)

    def test_19_blocked_move_message(self):
        output = run_menu(["2", "3", "U", "0"])
        self.assertIn("Blocked: that cell is a wall or outside the maze.", output)


if __name__ == "__main__":
    unittest.main()
