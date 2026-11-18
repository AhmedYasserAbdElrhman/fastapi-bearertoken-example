import json
from http import HTTPStatus
from .schemas import RegisterModel
from starlette.responses import Response



async def register(user: RegisterModel) -> Response:
    #Register user logic
    return Response(content=json.dumps({"message": "Success"}), status_code=HTTPStatus.CREATED) 