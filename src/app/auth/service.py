import hashlib, hmac, os, secrets
from app.auth.schemas import RegisterModel, LoginModel
from app.repositories.user_repository import get_user_by_username, create_user
from app.auth.jwt_service import create_access_token

def hash_password(password, salt):
    # Scramble password + salt one-way (can't be turned back into the password)
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
async def register(user: RegisterModel):
    if get_user_by_username(username=user.username) is not None:
        return False
    salt = os.urandom(16)
    hashed_password = hash_password(password=user.password, salt=salt)
    create_user(username=user.username, salt=salt, hashed_password=hashed_password)
    return True

async def login(user: LoginModel):
    database_user = get_user_by_username(username=user.username)
    if database_user is None:
        return False # User doesn't exist
    compared_hash = hash_password(password=user.password, salt=database_user.salt)
    if not hmac.compare_digest(compared_hash, database_user.hashed_password):
        return False # Wrong password
    return create_access_token(user_id=database_user.id)