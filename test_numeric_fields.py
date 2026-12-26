import unittest
from unittest.mock import patch

from Taiwan_ID_Number_Check import Taiwan_ID_Number_Check


class NumericFieldTests(unittest.TestCase):
    def test_invalid_final_character(self):
        self.assertIs(Taiwan_ID_Number_Check("A1" + "0" * 7 + "!"), False)

    def test_non_decimal_numeric_character(self):
        self.assertIs(Taiwan_ID_Number_Check("A1²" + "0" * 7), False)

    def assert_rejected_before_conversion(self, value):
        with patch("Taiwan_ID_Number_Check.int", create=True, wraps=int) as convert:
            self.assertIs(Taiwan_ID_Number_Check(value), False)
            convert.assert_not_called()

    def test_fullwidth_digit_in_each_numeric_position(self):
        for index in range(9):
            with self.subTest(position=index + 2):
                digits = ["1"] + ["0"] * 8
                digits[index] = "１" if index == 0 else "０"
                self.assert_rejected_before_conversion("A" + "".join(digits))

    def test_second_position_restriction(self):
        for digit in "03456789":
            with self.subTest(digit=digit):
                self.assert_rejected_before_conversion("A" + digit + "0" * 8)
