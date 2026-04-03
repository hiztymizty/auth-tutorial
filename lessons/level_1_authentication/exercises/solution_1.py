"""
Solution 1: Basic Login System (reference implementation)
"""

users = {
    "alice": "s3cretA",
    "bob": "p@ssB0b",
    "charlie": "charli3!",
}


def authenticate(username, password):
    """Return True if credentials are valid, False otherwise."""
    if username in users and users[username] == password:
        return True
    return False


def login():
    """Ask for credentials and attempt to log the user in."""
    username = input("Username: ")
    password = input("Password: ")

    if authenticate(username, password):
        print(f"Welcome, {username}! You are now logged in.")
    else:
        print("Invalid username or password.")


if __name__ == "__main__":
    login()
