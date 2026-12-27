from fastapi import APIRouter,Response as FastAPIResponse
from starlette import status

from src.core.security import hash, verify_password
from src.core.depends import UowDep
from src.exceptions import Forbidden
from src.schemas.users import RegisterModel, Response, AuthModel

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register",status_code=status.HTTP_201_CREATED)
async def register_user(uow:UowDep,register_dto:RegisterModel):
    user = register_dto.model_copy(
        update={
            "password":await hash(register_dto.password),
        }
    )
    result = await uow.users.add(**user.model_dump(),role="user")
    await uow.commit()
    return Response(message="Вы успешно зарегисрированы",uuid=str(result.id))



@router.post("/login")
async def auth(auth_model:AuthModel,uow:UowDep,response:FastAPIResponse):
    user = await uow.users.get_one(nickname=auth_model.nickname)
    try_verified = await verify_password(auth_model.password, user.password)
    if try_verified:
            response.set_cookie(key="_uid",value=str(user.id))
            return Response(message="Вы успешно авторизованы",uuid=str(user.id))
    else:
        raise Forbidden("Нет прав")


