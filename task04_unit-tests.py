import unittest
from io import StringIO
from contextlib import redirect_stdout
from task03 import Athlete

class TestAthleteSetter(unittest.TestCase):
    def test_setName_valid(self):
        athlete = Athlete("Original Name", "France", "01-01-2000")
        athlete.setName("New Name")
        self.assertEqual(athlete._name, "New Name")
    
    def test_setName_empty_raises_error(self):
        athlete = Athlete("Original Name", "France", "01-01-2000")
        with self.assertRaises(ValueError):
            athlete.setName("")
    
    def test_setCountry_valid(self):
        athlete = Athlete("Bobby Bob", "Bolivia", "1998-09-09")
        athlete.setCountry("Bora Bora")
        self.assertEqual(athlete._country, "Bora Bora")
    
    def test_setCountry_empty_raises_error(self):
        athlete = Athlete("Bobby Bob", "Bolivia", "1998-09-09")
        with self.assertRaises(ValueError):
            athlete.setCountry("")
    
    def test_setBirthdate_valid(self):
        athlete = Athlete("Bobby Bob", "Bolivia", "1998-09-09")
        athlete.setBirthdate("1998-09-29")
        self.assertEqual(athlete._birthdate, "1998-09-29")
    
    def test_setBirthdate_empty_raises_error(self):
        athlete = Athlete("Bobby Bob", "Bolivia", "1998-09-09")
        with self.assertRaises(ValueError):
            athlete.setBirthdate("")
    
    def test_setters_with_print_output(self):
        bob = Athlete("Bobby Bob", "Bolivia", "1998-09-09")
        bob.setCountry("Bora Bora")
        bob.setBirthdate("1998-09-29")
        
        f = StringIO()
        with redirect_stdout(f):
            bob.print()
        output = f.getvalue()
        
        self.assertIn("Bobby Bob", output)
        self.assertIn("Bora Bora", output)
        self.assertIn("1998-09-29", output)

if __name__ == "__main__":
    unittest.main()