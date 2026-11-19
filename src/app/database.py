#simple datastructure representation
_users = {}


def save_user(username, user_data):
    # Store a user's data under their username
    _users[username] = user_data

def get_user(username):
    # Fetch one user, or None if they don't exist
    return _users.get(username)
