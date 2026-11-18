from pydantic import BaseModel, Field

class RegisterModel(BaseModel):
    username: str = Field(ge=6)
    password: str = Field(ge=6)