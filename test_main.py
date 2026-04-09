import unittest
from main import process

class TestMain(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(process("hello"), "HeLlO")
    def test_case_2(self):
        self.assertEqual(process("world"), "WoRlD")
    def test_case_3(self):
        self.assertEqual(process(""), "")

if __name__ == "__main__":
    unittest.main()