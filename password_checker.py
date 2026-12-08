
import string
from pathlib import Path


# Load common passwords from project file
COMMON_PASSWORDS_FILE = Path(__file__).parent / "common_passwords.txt"


def load_common_passwords():
    if not COMMON_PASSWORDS_FILE.exists():
        return set()

    with open(COMMON_PASSWORDS_FILE, "r", encoding="utf-8") as file:
        return {
            line.strip().lower()
            for line in file
            if line.strip()
        }


COMMON_PASSWORDS = load_common_passwords()


# 1. Validate password input
def validate_password_input(password):

    if not isinstance(password, str):
        raise ValueError("Password must be a string.")

    if not password:
        raise ValueError("Password cannot be empty.")

    return True


# 2. Basic password checks
def check_length(password):
    return len(password) >= 12


def check_uppercase(password):
    return any(char.isupper() for char in password)


def check_lowercase(password):
    return any(char.islower() for char in password)


def check_digits(password):
    return any(char.isdigit() for char in password)


def check_special_chars(password):
    return any(char in string.punctuation for char in password)


# 3. Common password detection
def check_common_password(password):
    return password.lower() not in COMMON_PASSWORDS


# 4. Predictable pattern detection
def check_password_patterns(password):

    value = password.lower()

    # Detect repeated characters
    if any(
        value[i] == value[i + 1] == value[i + 2]
        for i in range(len(value) - 2)
    ):
        return False

    # Detect sequential characters
    sequences = [
        "abcdefghijklmnopqrstuvwxyz",
        "zyxwvutsrqponmlkjihgfedcba",
        "0123456789",
        "9876543210"
    ]

    for sequence in sequences:
        for i in range(len(sequence) - 2):
            if sequence[i:i + 3] in value:
                return False

    # Detect common keyboard patterns
    keyboard_patterns = [
        "qwerty", "asdf", "zxcv", "qwert"
    ]

    if any(pattern in value for pattern in keyboard_patterns):
        return False

    return True


# 5. Calculate password score
def calculate_strength(checks, password):

    score = 0

    # Length: maximum 30 points
    if len(password) >= 12:
        score += 30
    elif len(password) >= 8:
        score += 20
    elif len(password) >= 4:
        score += 10

    # Character variety
    if checks["uppercase"]:
        score += 10

    if checks["lowercase"]:
        score += 10

    if checks["digits"]:
        score += 10

    if checks["special_chars"]:
        score += 15

    # Security checks
    if checks["common_password"]:
        score += 15

    if checks["patterns"]:
        score += 10

    return score


# 6. Classify password strength
def classify_strength(score):

    if score < 40:
        return "Weak"

    elif score < 60:
        return "Fair"

    elif score < 80:
        return "Good"

    return "Strong"


# 7. Generate improvement suggestions
def generate_suggestions(checks, password):

    suggestions = []

    if len(password) < 12:
        suggestions.append(
            "Use a longer password with at least 12 characters."
        )

    if not checks["uppercase"]:
        suggestions.append(
            "Include uppercase letters."
        )

    if not checks["lowercase"]:
        suggestions.append(
            "Include lowercase letters."
        )

    if not checks["digits"]:
        suggestions.append(
            "Include numbers."
        )

    if not checks["special_chars"]:
        suggestions.append(
            "Include special characters."
        )

    if not checks["common_password"]:
        suggestions.append(
            "Avoid commonly used passwords."
        )

    if not checks["patterns"]:
        suggestions.append(
            "Avoid repeated or predictable character sequences."
        )

    if not suggestions:
        suggestions.append(
            "Your password passes all configured checks."
        )

    return suggestions


# 8. Main password analysis function
def analyze_password(password):

    validate_password_input(password)

    checks = {
        "length": check_length(password),
        "uppercase": check_uppercase(password),
        "lowercase": check_lowercase(password),
        "digits": check_digits(password),
        "special_chars": check_special_chars(password),
        "common_password": check_common_password(password),
        "patterns": check_password_patterns(password)
    }

    score = calculate_strength(checks, password)

    return {
        "score": score,
        "strength": classify_strength(score),
        "checks": checks,
        "suggestions": generate_suggestions(checks, password)
    }
