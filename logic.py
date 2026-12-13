
import string
from errors import InvalidPasswordError


def check_password(password):

    if not password:
        raise InvalidPasswordError("Password cannot be empty.")

    if not isinstance(password, str):
        raise InvalidPasswordError("Password must be text.")

    if any(ch.isspace() for ch in password):
        raise InvalidPasswordError("Spaces are not allowed.")

    rules = {
        "At least 8 characters": len(password) >= 8,
        "One uppercase letter": any(ch.isupper() for ch in password),
        "One lowercase letter": any(ch.islower() for ch in password),
        "One digit": any(ch.isdigit() for ch in password),
        "One special symbol": any(ch in string.punctuation for ch in password)
    }

    score = sum(rules.values())

    missing_rules = [
        rule for rule, passed in rules.items() if not passed
    ]

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return score, strength, missing_rules


def suggest_fix(missing_rules):

    if not missing_rules:
        return "Your password follows all security rules!"

    print("\nSuggestions to improve your password:")

    for rule in missing_rules:
        print("- Add " + rule)
