import jwt
from app.auth.config import settings



def create_access_token(user_id: int):
    payload = {
        "sub": str(user_id)
    }
    return jwt.encode(
        payload,
        settings.jwt_secret,
        settings.jwt_algorithm
    )

def verify_access_token(token: str) -> int | None:
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret,
            [settings.jwt_algorithm]
        )
        return int(payload["sub"])
    except (jwt.InvalidTokenError, ValueError, KeyError):
        return None