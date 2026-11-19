from pydantic import BaseModel, Field

class RegisterModel(BaseModel):
    username: str = Field(min_length=6)
    password: str = Field(min_length=6)

class LoginModel(BaseModel):
    username: str = Field(min_length=6)
    password: str