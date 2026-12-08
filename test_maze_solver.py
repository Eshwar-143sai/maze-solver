import unittest

from maze_solver import Stack, parse_maze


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


if __name__ == "__main__":
    unittest.main()
