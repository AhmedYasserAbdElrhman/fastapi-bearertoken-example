from app.auth.config import auth_config as settings
from fastapi import Depends, HTTPException, Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.in_memory_database import get_username_by_token

def verify_api_key(api_key: str = Header(default=None)):
    # Door 1: does the header match our one secret key?
    if api_key is None:
        raise HTTPException(status_code=401, detail="Missing API key")
    if api_key != settings.api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")

security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    username = get_username_by_token(token=token)
    if username is None:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return username