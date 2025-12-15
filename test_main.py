import unittest
from main import generate_key

class TestMain(unittest.TestCase):

    def test_generate_key(self):
        key = generate_key()
        self.assertTrue(key.startswith("pplx-"))
        self.assertEqual(len(key), 37)

if __name__ == '__main__':
    unittest.main()
