from getpass import getpass
import string
import os


# ------------------------------
# Password Checks
# ------------------------------

def check_length(password):
    return len(password) >= 8


def check_uppercase(password):
    return any(char.isupper() for char in password)


def check_lowercase(password):
    return any(char.islower() for char in password)


def check_digits(password):
    return any(char.isdigit() for char in password)


def check_symbols(password):
    return any(char in string.punctuation for char in password)


# ------------------------------
# Common Password Check
# ------------------------------

def check_common_password(password):
    file_path = os.path.join(
        os.path.dirname(__file__),
        "common_passwords.txt"
    )

    try:
        with open(file_path, "r") as file:
            common_passwords = {
                line.strip().lower()
                for line in file
                if line.strip()
            }

        return password.lower() in common_passwords

    except FileNotFoundError:
        return False


# ------------------------------
# Password Strength Calculation
# ------------------------------

def calculate_strength(password):
    checks = {
        "Length (8+ characters)": check_length(password),
        "Uppercase letter": check_uppercase(password),
        "Lowercase letter": check_lowercase(password),
        "Number": check_digits(password),
        "Special character": check_symbols(password)
    }

    score = sum(checks.values())

    if check_common_password(password):
        strength = "Very Weak"
    elif score <= 2:
        strength = "Weak"
    elif score == 3:
        strength = "Medium"
    elif score == 4:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return checks, strength


# ------------------------------
# Main Password Strength Checker
# ------------------------------

def password_strength_checker():

    print("=" * 50)
    print("       PASSWORD STRENGTH CHECKER")
    print("=" * 50)

    password = getpass("Enter your password: ")

    checks, strength = calculate_strength(password)

    print("\nPassword Strength:", strength)

    print("\nPassword Checks:")
    print("-" * 50)

    for check, result in checks.items():
        status = "PASS" if result else "FAIL"
        print(f"{check:<30} : {status}")

    if check_common_password(password):
        print("\nWARNING: This password is commonly used.")

    print("\n" + "=" * 50)
    print("Password checking completed.")
    print("=" * 50)

def calculate_score(password):
    score = 0

    if check_length(password):
        score += 1

    if check_uppercase(password):
        score += 1

    if check_lowercase(password):
        score += 1

    if check_digits(password):
        score += 1

    if check_symbols(password):
        score += 1

    if len(password) >= 12:
        score += 1

    if check_common_password(password):
        score -= 3

    return max(score, 0)