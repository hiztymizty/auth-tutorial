"""
Exercise 1: Build a Basic Login System

Your task:
    1. Add at least 3 users to the 'users' dictionary.
       Keys are usernames, values are passwords.

    2. Implement the authenticate() function.
       - It should return True if the username exists AND the password matches.
       - It should return False otherwise.

    3. Implement the login() function.
       - Ask the user for a username (input).
       - Ask the user for a password (input).
       - Call authenticate() with those values.
       - Print a success message if authentication passes.
       - Print "Invalid username or password." if it fails.
         (Remember: don't reveal WHICH part was wrong!)

Hints:
    - Use input() to get user input.
    - Check if a key exists in a dict with: if key in my_dict
    - Compare the stored value with: my_dict[key] == value
"""

# TODO: Add at least 3 username:password pairs
users = {
    "alice": "password123",
    "bob": "securepass",
    "charlie": "mypassword"

}


def authenticate(username, password):
    """Return True if credentials are valid, False otherwise."""
    # TODO: Implement this function
    if username in users and users[username] == password:
        return True
    else :
        return False


def login():
    """Ask for credentials and attempt to log the user in."""
    # TODO: Implement this function
    username = input("Username: ")
    password = input("Password: ")

    if authenticate(username, password):
        print(f"Welcome")
    else :
        print("Invalid username/password")

if __name__ == "__main__":
    login()
