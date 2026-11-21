from app.auth.config import auth_config as settings
from fastapi import Depends, HTTPException, Header
from fastapi.security import APIKeyHeader


def verify_api_key(api_key: str = Header(default=None)):
    # Door 1: does the header match our one secret key?
    if api_key is None:
        raise HTTPException(status_code=401, detail="Missing API key")
    if api_key != settings.api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")