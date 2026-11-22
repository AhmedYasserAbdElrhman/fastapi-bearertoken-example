import json
from fastapi import APIRouter, Depends
from .schemas import RegisterModel, LoginModel
from .service import register as register_service
from .service import login as login_service
from starlette.responses import Response
from http import HTTPStatus
from app.auth.dependencies import get_current_user

router = APIRouter()

@router.post("/register")
async def register(user: RegisterModel) -> Response:
    if not await register_service(user=user):
        return Response(content=json.dumps({"message": "Already Exist"}), status_code=HTTPStatus.CONFLICT)
    return Response(content=json.dumps({"message": "Success"}), status_code=HTTPStatus.CREATED)
        

@router.post("/login")
async def login(user: LoginModel) -> Response:
    token = await login_service(user=user)
    if not token:
        return Response(content=json.dumps({"message": "Fail"}), status_code=HTTPStatus.UNAUTHORIZED)
    return Response(content=json.dumps({"message": "Success", "access_token": token}), status_code=HTTPStatus.OK)

@router.get("/profile")
async def profile(current_user: str = Depends(get_current_user)) -> Response:
    return Response(content=json.dumps({"username": current_user}), status_code=HTTPStatus.OK)
