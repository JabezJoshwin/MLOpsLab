import unittest
from functions.fib import fibonacci

class TestFibonacci(unittest.TestCase):

    def test_negative_input(self):
        result = fibonacci(-5)
        self.assertIsNone(result)

    def test_zero_input(self):
        result = fibonacci(0)
        self.assertEqual(result, [0])

    def test_one_input(self):
        result = fibonacci(1)
        self.assertEqual(result, [0, 1])

    def test_two_input(self):
        result = fibonacci(2)
        self.assertEqual(result, [0, 1, 1])

    def test_five_input(self):
        result = fibonacci(5)
        self.assertEqual(result, [0, 1, 1, 2, 3, 5])

if __name__ == '__main__':
    print("URK23CS1087")
    unittest.main()