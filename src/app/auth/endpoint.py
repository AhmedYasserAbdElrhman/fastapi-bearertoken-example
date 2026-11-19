from fastapi import APIRouter
from .schemas import RegisterModel, LoginModel
from .service import register as register_service
from .service import login as login_service

router = APIRouter()

@router.post("/register")
async def register(user: RegisterModel):
    return await register_service(user=user)

@router.post("/login")
async def login(user: LoginModel):
    return await login_service(user=user)