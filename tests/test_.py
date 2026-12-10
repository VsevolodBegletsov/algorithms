import unittest
from src.sort import bubble_sort, quick_sort
from src.gcd import gcd_iter, gcd_rec
from src.stack import Stack
from src.generators import *

class TestGCD(unittest.TestCase):

    def test_empty_gcd_iter(self):
        with self.assertRaises(TypeError):
            gcd_iter()

    def test_empty_gcd_rec(self):
        with self.assertRaises(TypeError):
            gcd_rec()

    def test_gcd_iter_one(self):
        with self.assertRaises(TypeError):
            gcd_iter(100)

    def test_gcd_rec_one(self):
        with self.assertRaises(TypeError):
            gcd_rec(100)

class TestGenerators(unittest.TestCase):

    def test_empty_generate_random(self):
        with self.assertRaises(TypeError):
            generate_random()

    def test_empty_generate_duplicates(self):
        with self.assertRaises(TypeError):
            generate_duplicates()

    def test_same_seed_generate_random(self):
        self.assertEqual(generate_random(5, 5), generate_random(5, 5))

    def test_same_seed_generate_duplicates(self):
        self.assertEqual(generate_duplicates(5, 5, 3), generate_duplicates(5, 5, 3))

class TestSorts(unittest.TestCase):

    def test_empty_bubble_sort(self):
        self.assertEqual(bubble_sort([]), [])

    def test_empty_quick_sort(self):
        self.assertEqual(quick_sort([]), [])

    def test_one_bubble_sort(self):
        self.assertEqual(bubble_sort([2]), [2])

    def test_one_quick_sort(self):
        self.assertEqual(quick_sort([2]), [2])

    def test_sorted_bubble_sort(self):
        self.assertEqual(bubble_sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_sorted_quick_sort(self):
        self.assertEqual(quick_sort([1, 2, 3, 4, 5]), [1, 2, 3, 4, 5])

    def test_reversed_bubble_sort(self):
        self.assertEqual(bubble_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_reversed_quick_sort(self):
        self.assertEqual(quick_sort([5, 4, 3, 2, 1]), [1, 2, 3, 4, 5])

    def test_duplicated_bubble_sort(self):
        self.assertEqual(bubble_sort([2, 2, 5, 4, 1, 1]), [1, 1, 2, 2, 4, 5])

    def test_duplicated_quick_sort(self):
        self.assertEqual(quick_sort([2, 2, 5, 4, 1, 1]), [1, 1, 2, 2, 4, 5])

    def test_negative_bubble_sort(self):
        self.assertEqual(bubble_sort([-1, 1, -2, 2, -3, -4, 5]), [-4, -3, -2, -1, 1, 2, 5])

    def test_negative_quick_sort(self):
        self.assertEqual(quick_sort([-1, 1, -2, 2, -3, -4, 5]), [-4, -3, -2, -1, 1, 2, 5])

class TestStack(unittest.TestCase):

    def test_empty_push(self):
        stack = Stack()
        with self.assertRaises(TypeError):
            stack.push()

    def test_empty_pop(self):
        stack = Stack()
        with self.assertRaises(IndexError):
            stack.pop()

