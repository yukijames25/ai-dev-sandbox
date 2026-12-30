import unittest

from duration import to_minutes


class ToMinutesTest(unittest.TestCase):
    def test_converts(self):
        self.assertEqual(to_minutes(1, 30), 90)

    def test_rejects_negative(self):
        with self.assertRaises(ValueError):
            to_minutes(-1, 0)


if __name__ == "__main__":
    unittest.main()
