import getpass
import hashlib

symbols = "!@#$%^&*()-_=+[]{}|;:',.<>?/`~"


def hash_password(password):
    # Scramble the password so we never store the real one
    return hashlib.sha256(password.encode()).hexdigest()


def password_problem(password):
    # Returns a message if the password is weak, or "" if it is fine
    if len(password) < 12:
        return "Too short. Use at least 12 characters."
    if " " in password:
        return "No spaces allowed."
    if not any(c.isupper() for c in password):
        return "Add an uppercase letter."
    if not any(c.islower() for c in password):
        return "Add a lowercase letter."
    if not any(c.isdigit() for c in password):
        return "Add a number."
    if not any(c in symbols for c in password):
        return "Add a symbol like ! or @."
    return ""


# ---------- SIGNUP ----------
while True:
    password = getpass.getpass("Create a password: ")
    problem = password_problem(password)

    if problem != "":
        print(problem)
        continue  # go back to the top and ask again

    again = getpass.getpass("Type it again: ")
    if password != again:
        print("Passwords do not match.")
        continue

    saved_hash = hash_password(password)
    print("Password saved!")
    break


# ---------- LOGIN ----------
logged_in = False

for attempt in range(3):
    guess = getpass.getpass("Enter your password: ")

    if hash_password(guess) == saved_hash:
        logged_in = True
        break

    print("Wrong password!", 2 - attempt, "attempts left")

if logged_in:
    print("Access granted!")
else:
    print("Account locked!")