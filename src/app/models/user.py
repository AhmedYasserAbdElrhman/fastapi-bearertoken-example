from pydantic import BaseModel

class User(BaseModel):
    id: int
    username: str
    salt: bytes
    hashed_password: bytes