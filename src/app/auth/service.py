import json
from http import HTTPStatus
from .schemas import RegisterModel, LoginModel
from starlette.responses import Response



async def register(user: RegisterModel) -> Response:
    #Register user logic
    return Response(content=json.dumps({"message": "Success"}), status_code=HTTPStatus.CREATED)

async def login(user: LoginModel) -> Response:
    #Login logic
    return Response(content=json.dumps({"message": "Success"}), status_code=HTTPStatus.OK)