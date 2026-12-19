import unittest
from io import StringIO
from pathlib import Path
from statistics import StatisticsError
from tempfile import TemporaryDirectory
from unittest.mock import patch

from chenanlib import int_float_edition as numbers
from chenanlib.chenanoriginal import IOtools, arraytools, filetools, mathtools, stringtools


class ToolsTests(unittest.TestCase):
    def test_arrays(self):
        self.assertEqual(arraytools.find_min(("z", "a")), "a")
        self.assertEqual(arraytools.find_max([1, 2]), 2)
        self.assertEqual(arraytools.unique(([1], [1], [2])), [[1], [2]])
        self.assertEqual(arraytools.chunks((1, 2, 3), 2), [(1, 2), (3,)])
        with self.assertRaises(ValueError):
            arraytools.chunks([], 0)

    def test_math(self):
        self.assertEqual(mathtools.clamp(8, 0, 5), 5)
        self.assertEqual(mathtools.digit_sum(-502), 7)
        self.assertTrue(mathtools.is_square(10 ** 100))
        self.assertFalse(mathtools.is_square(-1))
        with self.assertRaises(ValueError):
            mathtools.clamp(3, 5, 1)

    def test_numbers(self):
        self.assertEqual(numbers.find_min(iter([2, -1.5])), -1.5)
        self.assertEqual(numbers.find_max([1, 2.5]), 2.5)
        self.assertEqual(numbers.mean([1, 2.5]), 1.75)
        self.assertEqual(numbers.parse_number("9007199254740993"), 9007199254740993)
        self.assertEqual(numbers.parse_number("1.2e-2"), 0.012)
        with self.assertRaises(ValueError):
            numbers.mean([])

    def test_median(self):
        data = [3, 1, 2]
        self.assertEqual(numbers.median(data), 2)
        self.assertEqual(data, [3, 1, 2])
        self.assertEqual(numbers.median(iter([1, 4])), 2.5)
        self.assertEqual(numbers.median([1.5, -2, 1.5]), 1.5)
        with self.assertRaises(StatisticsError):
            numbers.median([])

    def test_strings(self):
        self.assertEqual(stringtools.clean_spaces(" a  b\tc "), "a b c")
        self.assertTrue(stringtools.is_palindrome("Never odd or even!"))
        self.assertEqual(stringtools.between("[]", "[", "]"), "")
        self.assertIsNone(stringtools.between("[x", "[", "]"))

    def test_console(self):
        with patch("builtins.input", side_effect=["bad", "4", "1 -2"]):
            with patch("sys.stdout", new_callable=StringIO) as out:
                self.assertEqual(IOtools.read_int(), 4)
                IOtools.print_lines(IOtools.read_ints())
                self.assertEqual(out.getvalue(), "Please enter an integer.\n1\n-2\n")

    def test_files(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "sample.txt"
            filetools.write_lines(path, ["café", "", "end"])
            with self.assertRaises(FileExistsError):
                filetools.write_lines(path, [])
            self.assertEqual(filetools.read_lines(path), ["café", "", "end"])
            self.assertEqual(filetools.list_files(folder, "*.txt"), [path])
            filetools.write_lines(path, ["new"], overwrite=True)
            self.assertEqual(filetools.read_lines(path), ["new"])

    def test_count_lines(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "sample.txt"
            for text, count in [("", 0), ("a\n\nb", 3), ("a\n", 1)]:
                with self.subTest(text=text):
                    path.write_text(text, encoding="utf-8")
                    self.assertEqual(filetools.count_lines(path), count)

            path.write_text("first\nsecond", encoding="utf-16")
            self.assertEqual(filetools.count_lines(str(path), encoding="utf-16"), 2)
