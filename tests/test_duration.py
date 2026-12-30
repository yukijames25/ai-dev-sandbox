import unittest

from duration import format_minutes, parse_duration, to_minutes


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


class ParseDurationTest(unittest.TestCase):
    def test_hours_and_minutes(self):
        self.assertEqual(parse_duration("1時間30分"), 90)

    def test_hours_only(self):
        self.assertEqual(parse_duration("1時間"), 60)

    def test_minutes_only(self):
        self.assertEqual(parse_duration("45分"), 45)

    def test_boundaries(self):
        self.assertEqual(parse_duration("0分"), 0)
        self.assertEqual(parse_duration("2時間0分"), 120)
        self.assertEqual(parse_duration("90分"), 90)

    def test_rejects_invalid(self):
        for text in ["", "abc", "1時間abc", "30分1時間", "時間", "-1分",
                     "1.5時間", " 1分", "1分\n", "１時間"]:
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_duration(text)

    def test_rejects_non_string(self):
        with self.assertRaises(ValueError):
            parse_duration(None)


if __name__ == "__main__":
    unittest.main()
