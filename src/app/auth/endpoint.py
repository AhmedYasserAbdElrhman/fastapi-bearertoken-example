from fastapi import APIRouter
from .schemas import RegisterModel
from .service import register as register_service

router = APIRouter()

@router.post("/register")
async def register(user: RegisterModel):
    #Register user logic
    return await register_service(user=user)