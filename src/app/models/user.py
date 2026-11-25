from pydantic import BaseModel

class User(BaseModel):
    id: int
    username: str
    salt: str
    hashed_password: str