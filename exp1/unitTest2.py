import unittest
from functions.palindrome import pal

class testPal(unittest.TestCase):
    def test_t1(self):
        self.assertEqual(pal(""), False)
        
    def test_t2(self):
        self.assertEqual(pal("Richan"), False)
        
    def test_t3(self):
        self.assertEqual(pal("racecar"), True)
        
if __name__ == "__main__":
    print("URK23CS1087")
    unittest.main()