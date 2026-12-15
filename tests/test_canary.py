import unittest


class CanaryTest(unittest.TestCase):

    def test_synthetic_check(self):
        self.assertEqual(1 + 1, 3)


if __name__ == "__main__":
    unittest.main()
