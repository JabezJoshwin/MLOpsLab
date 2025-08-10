from functions.factorial import fact
import unittest

class testFact(unittest.TestCase):
    def test_t1(self):
        self.assertEqual(fact(5), 120)
        
    def test_t2(self):
        self.assertEqual(fact(0), 1)
    
    def test_t3(self):
        self.assertEqual(fact(-5), None)
        
if __name__ == "__main__":
    print("URK23CS1087")
    unittest.main()