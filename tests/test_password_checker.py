
import unittest

from password_checker import (
    validate_password_input,
    check_length,
    check_uppercase,
    check_lowercase,
    check_digits,
    check_special_chars,
    check_common_password,
    check_password_patterns,
    calculate_strength,
    classify_strength,
    generate_suggestions,
    analyze_password
)


class TestPasswordChecker(unittest.TestCase):

    # Input validation tests
    def test_empty_password(self):
        with self.assertRaises(ValueError):
            validate_password_input("")

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            validate_password_input(None)

    # Basic password checks
    def test_length(self):
        self.assertTrue(check_length("SecurePass123!"))

    def test_uppercase(self):
        self.assertTrue(check_uppercase("SecurePass"))

    def test_lowercase(self):
        self.assertTrue(check_lowercase("securepass"))

    def test_digits(self):
        self.assertTrue(check_digits("Password123"))

    def test_special_characters(self):
        self.assertTrue(check_special_chars("Password@123"))

    # Security detection tests
    def test_common_password(self):
        self.assertFalse(check_common_password("password"))

    def test_predictable_pattern(self):
        self.assertFalse(check_password_patterns("abcSecure123"))

    def test_repeated_characters(self):
        self.assertFalse(check_password_patterns("Secureaaa123!"))

    # Scoring tests
    def test_classify_weak(self):
        self.assertEqual(classify_strength(20), "Weak")

    def test_classify_fair(self):
        self.assertEqual(classify_strength(50), "Fair")

    def test_classify_good(self):
        self.assertEqual(classify_strength(70), "Good")

    def test_classify_strong(self):
        self.assertEqual(classify_strength(90), "Strong")

    # Complete analysis test
    def test_complete_analysis(self):
        result = analyze_password("SecurePass@2026")

        self.assertIn("score", result)
        self.assertIn("strength", result)
        self.assertIn("checks", result)
        self.assertIn("suggestions", result)


if __name__ == "__main__":
    unittest.main()
