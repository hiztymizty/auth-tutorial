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
users = {}


def authenticate(username, password):
    """Return True if credentials are valid, False otherwise."""
    # TODO: Implement this function
    pass


def login():
    """Ask for credentials and attempt to log the user in."""
    # TODO: Implement this function
    pass


if __name__ == "__main__":
    login()
