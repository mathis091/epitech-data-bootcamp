import unittest
from task00 import multiply, multiply2, multiply10, getSecondMax

class TestMultiply(unittest.TestCase):
    def test_multiply_integers(self):
        self.assertEqual(multiply(3, 4), 12)
    def test_multiply_floats(self):
        self.assertAlmostEqual(multiply(1.5, 2), 3.0)

class TestMultiply2(unittest.TestCase):
    def test_multiply2_integers(self):
        self.assertEqual(multiply2(2), 4)
    def test_multiply2_floats(self):
        self.assertAlmostEqual(multiply2(1.5), 3.0)

class TestMultiply10(unittest.TestCase):
    def test_multiply10_integers(self):
        self.assertEqual(multiply10(3), 30)
    def test_multiply10_floats(self):
        self.assertAlmostEqual(multiply10(1.5), 15.0)

class TestGetSecondMax(unittest.TestCase):
    def test_getSecondMax_normal(self):
        self.assertEqual(getSecondMax([1, 3, 2]), 2)
    def test_getSecondMax_with_duplicates(self):
        self.assertEqual(getSecondMax([1, 3, 3, 2]), 3)

if __name__ == "__main__":
    unittest.main()