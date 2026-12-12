
import unittest
from addition import a, b, add

class TestAddition(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(a, b), 30)

if __name__ == '__main__':
    unittest.main()