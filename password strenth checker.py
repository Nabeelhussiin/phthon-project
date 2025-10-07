import re


def check_password_strength(password):
    strength = {
        'length': len(password) >= 8,
        'lowercase': re.search(r'[a-z]', password) is not None,
        'uppercase': re.search(r'[A-Z]', password) is not None,
        'digit': re.search(r'\d', password) is not None,
        # is not none means if match found retuen true
        'special': re.search(r'[!@#$%^&*(),.?":{}|<>]', password) is not None
    }

    score = sum(strength.values())

    print("\nPassword Strength Check:")
    for key, value in strength.items():
        print(f"- {key.capitalize()}: {'✅' if value else '❌'}")

    if score == 5:
        print("\nOverall Strength of Password : Strong 💪")
    elif score >= 3:
        print("\nOverall Strength  of Password: Moderate   ⚠️")
    else:
        print("\nOverall Strength  of Password: Weak ❌")


if __name__ == "__main__":
    passwd = input("Enter a password to check the strength: ")
    check_password_strength(passwd)
