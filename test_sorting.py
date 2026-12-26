import unittest
from benchmark import insertion_sort, merge_sort, quick_sort


class TestSortingAlgorithms(unittest.TestCase):
    def setUp(self):
        self.cases = [
            [],
            [1],
            [3, 1, 2],
            [5, 4, 3, 2, 1],
            [1, 2, 3, 4, 5],
            [10, -1, 2, 5, 0, 2, -5],
        ]

    def test_insertion_sort(self):
        for case in self.cases:
            self.assertEqual(insertion_sort(case), sorted(case))

    def test_merge_sort(self):
        for case in self.cases:
            self.assertEqual(merge_sort(case), sorted(case))

    def test_quick_sort(self):
        for case in self.cases:
            self.assertEqual(quick_sort(case), sorted(case))


if __name__ == "__main__":
    unittest.main()
