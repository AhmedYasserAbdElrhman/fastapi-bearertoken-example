from fastapi import APIRouter
from src.app.register.schemas import RegisterModel
from starlette.responses import Response

import json
from http import HTTPStatus

router = APIRouter()

@router.post("/register")
def register(user: RegisterModel) -> Response:
    #Register user logic
    return Response(content=json.dump({"message": "Succsess"}), status_code=HTTPStatus.CREATED)