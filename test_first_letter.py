import unittest

from Taiwan_ID_Number_Check import Taiwan_ID_Number_Check


class FirstLetterTests(unittest.TestCase):
    def test_invalid_first_character_returns_false(self):
        for lead in ("!", "7", "İ", "Ａ", "Α", "K"):
            with self.subTest(lead=lead):
                self.assertIs(Taiwan_ID_Number_Check(lead + "2" + "0" * 8), False)

    def test_kelvin_sign_is_rejected_before_conversion(self):
        # Lowercasing K to k would let the final '?' reach int().
        self.assertIs(Taiwan_ID_Number_Check("K" + "2" + "0" * 7 + "?"), False)
