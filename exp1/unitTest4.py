import unittest
from functions.sort import sorting
class testSort(unittest.TestCase):
    def test_t1(self):
        self.assertEqual(sorting([5 ,3 ,1, 2]), [1, 2, 3, 5])
        
    def test_t2(self):
        self.assertEqual(sorting([10, 9, 7, 8]), [7, 8, 9, 10])
        
if __name__ == "__main__":
    print("URK23CS1087")
    unittest.main()