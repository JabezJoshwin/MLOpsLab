from functions.prime import prime
import unittest

class testPrime(unittest.TestCase):
    def test_t1(self):
        self.assertFalse(prime(0))
        
    def test_t2(self):
        self.assertFalse(prime(-3))
        
    def test_t3(self):
        self.assertTrue(prime(5))
        
if __name__ == "__main__":
    print("URK23CS1087")
    unittest.main()
