from fastapi import APIRouter
from fastapi.responses import JSONResponse

from src.project_api.validators.user_register_validator import UserRegisterValidator

user_router = APIRouter(tags=["Usuários"], prefix="/users")

@user_router.put("/users")
async def get_users(body: UserRegisterValidator):
    dict_body = dict(body)
    return JSONResponse(
        status_code=201, 
        content=
        {"message": "Usuário criado com sucesso", 
        "att": dict_body
                         })

    