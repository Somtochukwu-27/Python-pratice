import re

COMMON_PASSWORDS = {
    "123456", "123456789", "12345678", "12345", "111111", "000000",
    "qwerty", "qwerty123", "1q2w3e4r", "asdfghjkl",
    "password", "password1", "admin", "welcome", "dragon", "monkey"
}

def check_password_strength(password):
    """Evaluates password strength on a 0-5 scale and returns score, rating, and feedback."""
    if not password:
        return 0, "Invalid", ["Password cannot be empty."]

    if password.lower() in COMMON_PASSWORDS:
        return 0, "Very Weak", ["This is a commonly breached password. Choose something unique."]

    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Include at least one lowercase letter.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Include at least one uppercase letter.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Include at least one number.")

    if re.search(r"[^a-zA-Z0-9\s]", password):
        score += 1
    else:
        feedback.append("Include at least one special character (e.g., !, @, #).")

    ratings = {0: "Very Weak", 1: "Very Weak", 2: "Weak", 3: "Moderate", 4: "Strong", 5: "Very Strong"}
    return score, ratings[score], feedback


def main():
    print("=== Password Strength Checker ===")
    while True:
        password = input("Enter a password to test (or 'exit' to quit): ")
        if password.lower() == "exit":
            print("Goodbye!")
            break

        score, rating, feedback = check_password_strength(password)
        print("Score:", score, "/ 5 -", rating)

        if feedback:
            print("Suggestions:")
            for tip in feedback:
                print(" -", tip)


if __name__ == "__main__":
    main()
