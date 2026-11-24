#simple datastructure representation
_users = {}
_tokens = {}

def save_user(username, user_data):
    # Store a user's data under their username
    _users[username] = user_data

def get_user(username):
    # Fetch one user, or None if they don't exist
    return _users.get(username)

def save_token(token, username):
    _tokens[token] = username

def get_username_by_token(token):
    return _tokens.get(token)