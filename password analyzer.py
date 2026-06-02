import re
import random
import string

common_passwords = [
    "password",
    "123456",
    "12345678",
    "admin",
    "qwerty",
    "welcome"
]

def check_password(password):
    score = 0
    feedback = []

    # Length Check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password kam se kam 8 characters ka hona chahiye.")

    # Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Kam se kam 1 uppercase letter add karein.")

    # Lowercase Check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Kam se kam 1 lowercase letter add karein.")

    # Number Check
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Kam se kam 1 number add karein.")

    # Special Character Check
    if re.search(r"[!@#$%^&*()_+=<>?/]", password):
        score += 1
    else:
        feedback.append("Kam se kam 1 special character add karein.")

    # Common Password Check
    if password.lower() in common_passwords:
        score = 0
        feedback.append("Yeh common password hai. Iska use mat karein.")

    # Strength Rating
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    elif score <= 6:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, feedback


def generate_password():
    upper = random.choice(string.ascii_uppercase)
    lower = random.choice(string.ascii_lowercase)
    digit = random.choice(string.digits)
    special = random.choice("!@#$%^&*")

    others = ''.join(
        random.choice(
            string.ascii_letters +
            string.digits +
            "!@#$%^&*"
        ) for _ in range(8)
    )

    password = upper + lower + digit + special + others

    password_list = list(password)
    random.shuffle(password_list)

    return ''.join(password_list)


print("===== PASSWORD STRENGTH ANALYZER =====")

password = input("Password Enter Karein: ")

strength, feedback = check_password(password)

print("\nPassword Strength:", strength)

if feedback:
    print("\nSuggestions:")
    for item in feedback:
        print("-", item)

print("\nSuggested Strong Password:")
print(generate_password())