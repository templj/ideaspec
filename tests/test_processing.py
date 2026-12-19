"""Tests for processing utilities."""

import unittest

import ideaspec as idea


class FlattenListTests(unittest.TestCase):
    def test_flattens_list_of_lists(self):
        self.assertEqual(idea.flatten_list([[1, 2], [3], [], [4, 5]]), [1, 2, 3, 4, 5])


if __name__ == "__main__":
    unittest.main()
