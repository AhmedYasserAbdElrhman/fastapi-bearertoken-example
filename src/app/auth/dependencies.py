from app.auth.config import settings
from fastapi import Depends, HTTPException, Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.auth.jwt_service import verify_access_token
from app.repositories.user_repository import get_user_by_id
def verify_api_key(api_key: str = Header(default=None)):
    # Door 1: does the header match our one secret key?
    if api_key is None:
        raise HTTPException(status_code=401, detail="Missing API key")
    if api_key != settings.api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")

security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    user_id = verify_access_token(token)
    if user_id is None:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    user_data = get_user_by_id(id=user_id)
    if user_data is None:
        raise HTTPException(status_code=401, detail="User not found")
    return user_data