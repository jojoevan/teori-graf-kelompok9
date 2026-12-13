"""
Pengujian. Jalankan dari folder praktikum-1:
    python3 -m unittest discover -s tests -v

Kebenaran dibuktikan dengan membandingkan hasil tree terhadap brute force
(mencoba semua kombinasi) pada ratusan urutan acak berukuran kecil.
"""

import os
import random
import sys
import unittest
from itertools import combinations

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from lis_dp import lis_length  # noqa: E402
from lis_tree import LISTree  # noqa: E402
from sequence_input import SLIDE_EXAMPLE, parse_sequence  # noqa: E402


def brute_force(seq, strict=True):
    """Semua LIS sebagai tuple posisi (0-based), dengan mencoba semua kombinasi."""
    ok = (lambda a, b: a < b) if strict else (lambda a, b: a <= b)
    for size in range(len(seq), 0, -1):
        found = [
            idx for idx in combinations(range(len(seq)), size)
            if all(ok(seq[idx[k]], seq[idx[k + 1]]) for k in range(size - 1))
        ]
        if found:
            return set(found)
    return set()


def positions(tree, **kwargs):
    return {tuple(n.index for n in p) for p in tree.all_lis(**kwargs)}


class TestSlideExample(unittest.TestCase):
    def test_example_from_slide(self):
        tree = LISTree(SLIDE_EXAMPLE)
        values = {tuple(n.value for n in p) for p in tree.all_lis()}
        self.assertEqual(tree.length, 4)
        self.assertEqual(tree.count(), 4)
        self.assertEqual(values, {(4, 7, 8, 11), (1, 7, 8, 11), (1, 2, 8, 11), (0, 2, 8, 11)})

    def test_tree_path_is_a_lis(self):
        tree = LISTree(SLIDE_EXAMPLE)
        path = tree.tree_path()
        self.assertEqual(len(path), 4)
        self.assertIn(tuple(n.index for n in path), positions(tree))


class TestAgainstBruteForce(unittest.TestCase):
    def test_random_sequences(self):
        rng = random.Random(2024)
        for _ in range(400):
            seq = [rng.randint(0, 6) for _ in range(rng.randint(1, 9))]
            for strict in (True, False):
                with self.subTest(seq=seq, strict=strict):
                    tree = LISTree(seq, strict=strict)
                    expected = brute_force(seq, strict)
                    self.assertEqual(tree.length, len(next(iter(expected))))
                    self.assertEqual(tree.length, lis_length(seq, strict))
                    self.assertEqual(tree.count(), len(expected))
                    self.assertEqual(positions(tree), expected)


class TestEdgeCases(unittest.TestCase):
    def test_empty(self):
        tree = LISTree([])
        self.assertEqual(tree.length, 0)
        self.assertEqual(tree.count(), 0)
        self.assertEqual(list(tree.all_lis()), [])
        self.assertEqual(tree.tree_path(), [])

    def test_single(self):
        self.assertEqual(LISTree([7]).length, 1)

    def test_decreasing(self):
        tree = LISTree([5, 4, 3, 2, 1])
        self.assertEqual(tree.length, 1)
        self.assertEqual(tree.count(), 5)

    def test_duplicates_strict_vs_non_strict(self):
        self.assertEqual(LISTree([1, 3, 3, 5]).length, 3)
        self.assertEqual(LISTree([1, 3, 3, 5], strict=False).length, 4)

    def test_unique_values(self):
        tree = LISTree([1, 2, 1, 2])
        self.assertEqual(tree.count(), 3)
        self.assertEqual(len(list(tree.all_lis(unique=True))), 1)

    def test_limit(self):
        tree = LISTree([3, 2, 1, 6, 5, 4])  # 3 x 3 = 9 LIS
        self.assertEqual(tree.count(), 9)
        self.assertEqual(len(list(tree.all_lis(limit=4))), 4)

    def test_long_sequence_no_recursion_error(self):
        seq = list(range(1500))
        tree = LISTree(seq)
        self.assertEqual(tree.length, 1500)
        self.assertEqual(len(next(tree.all_lis())), 1500)

    def test_floats_and_negatives(self):
        tree = LISTree([-1.5, -2, 0.5, 0.25, 3])
        self.assertEqual(tree.length, 3)


class TestParsing(unittest.TestCase):
    def test_separators(self):
        self.assertEqual(parse_sequence("4, 1 13;7\n0"), [4, 1, 13, 7, 0])

    def test_float(self):
        self.assertEqual(parse_sequence("1.5 -2"), [1.5, -2])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            parse_sequence("1 dua 3")
        with self.assertRaises(ValueError):
            parse_sequence("1 nan 3")


if __name__ == "__main__":
    unittest.main()
