from contextlib import redirect_stdout
from io import StringIO
import unittest

from task01 import Athlete

class TestAddRecord(unittest.TestCase):
    def test_add_record_new(self):
        athlete = Athlete("Test", "Country", "01-01-2000")
        athlete.add_record("Coupe", 1)
        self.assertEqual(athlete.records["Coupe"], 1)
        
    def test_add_record_update(self):
        athlete = Athlete("Test", "Country", "01-01-2000")
        athlete.add_record("Coupe", 1)
        athlete.add_record("Coupe", 10)
        self.assertEqual(athlete.records["Coupe"], 10)

class TestPrint(unittest.TestCase):
    def test_print_basic(self):
        athlete = Athlete("Test", "Country", "01-01-2000")
        f = StringIO()
        with redirect_stdout(f):
            athlete.print()
        
        output = f.getvalue()
        self.assertIn("Test", output)
        self.assertIn("Country", output)
        self.assertIn("01-01-2000", output)

    def test_print_records(self):
        athlete = Athlete("Test", "Country", "01-01-2000")
        athlete.add_record("Coupe", 1)
        athlete.add_record("Coupe2", 10)
        f = StringIO()
        with redirect_stdout(f):
            athlete.print()
        
        output = f.getvalue()
        self.assertIn("Coupe", output)
        self.assertIn("1", output)
        self.assertIn("Coupe2", output)
        self.assertIn("10", output)

if __name__ == "__main__":
    unittest.main()