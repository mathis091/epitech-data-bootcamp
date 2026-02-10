import unittest
from task00 import multiply, multiply2, multiply10, getSecondMax

class TestAthlete(unittest.TestCase):
    def test_add_record(self):
        self.assertEqual(multiply(3, 4), 12)
    def test_multiply_floats(self):
        self.assertAlmostEqual(multiply(1.5, 2), 3.0)

class TestMultiply2(unittest.TestCase):
    def test_multiply2_integers(self):
        self.assertEqual(multiply2(2), 4)
    def test_multiply2_floats(self):
        self.assertAlmostEqual(multiply2(1.5), 3.0)

if __name__ == "__main__":
    unittest.main()