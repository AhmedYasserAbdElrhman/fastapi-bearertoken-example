import hashlib, hmac, os, secrets
from app.auth.schemas import RegisterModel, LoginModel
from app.in_memory_database import save_user, get_user, save_token, get_username_by_token

def hash_password(password, salt):
    # Scramble password + salt one-way (can't be turned back into the password)
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
def issue_token(username):
    token = secrets.token_urlsafe(32)
    save_token(token=token, username=username)
    return token

async def register(user: RegisterModel):
    if get_user(username=user.username) is not None:
        return False
    salt = os.urandom(16)
    hashed_password = hash_password(password=user.password, salt=salt)
    save_user(username=user.username, user_data={"salt": salt, "hash": hashed_password})
    return True

async def login(user: LoginModel):
    database_user = get_user(username=user.username)
    if database_user is None:
        return False # User doesn't exist
    compared_hash = hash_password(password=user.password, salt=database_user["salt"])
    if not hmac.compare_digest(compared_hash, database_user["hash"]):
        return False # Wrong password
    return issue_token(username=user.username)