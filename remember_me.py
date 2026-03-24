from pathlib import Path
import json

def stored_username(path):
    """Gets stored username if available"""
    if path.exists():
        contents = path.read_text()
        username = json.loads(contents)
        return username
    else:
        return None

def get_new_username(path):
    """Prompt for new username"""
    username = input("What is your username? ")
    contents = json.dumps(username)
    path.write_text(contents)
    return username


def greet_user():
    """Greets the user by name"""
    path = Path('username.json')
    username = stored_username(path)
    if username:
        answer = input(f"Are you {username}? (y/n) ")
        if answer == 'y':
            print(f"Welcome back {username}.")
        else:
            username = get_new_username(path)
            print(f"We'll remember when you come back {username}.")
    else:
        username = get_new_username(path)
        print(f"We'll remember when you come back {username}.")

greet_user()
