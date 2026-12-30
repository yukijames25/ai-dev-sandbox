import unittest

from duration import format_minutes, to_minutes


class ToMinutesTest(unittest.TestCase):
    def test_converts(self):
        self.assertEqual(to_minutes(1, 30), 90)

    def test_rejects_negative(self):
        with self.assertRaises(ValueError):
            to_minutes(-1, 0)


class FormatMinutesTest(unittest.TestCase):
    def test_hours_and_minutes(self):
        self.assertEqual(format_minutes(90), "1時間30分")

    def test_omits_zero_minutes(self):
        self.assertEqual(format_minutes(60), "1時間")

    def test_omits_zero_hours(self):
        self.assertEqual(format_minutes(45), "45分")

    def test_zero(self):
        self.assertEqual(format_minutes(0), "0分")

    def test_rejects_negative(self):
        with self.assertRaises(ValueError):
            format_minutes(-1)

    def test_boundaries(self):
        self.assertEqual(format_minutes(59), "59分")
        self.assertEqual(format_minutes(61), "1時間1分")
        self.assertEqual(format_minutes(120), "2時間")


if __name__ == "__main__":
    unittest.main()
