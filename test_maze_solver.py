import unittest

from maze_solver import Stack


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


if __name__ == "__main__":
    unittest.main()
