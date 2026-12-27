from typing import AsyncGenerator, Annotated

from fastapi import Depends,Request

from src.database import async_session
from src.exceptions import Unauthorized, NotFound, Forbidden
from src.uow import UnitOfWork


async def get_uow():
    async with UnitOfWork(async_session) as uow:
        yield uow


UowDep = Annotated[UnitOfWork,Depends(get_uow)]


class Authorization:
    def __init__(self,role:str):
        self.role = role

    async def __call__(self,uow: UowDep,request: Request):
        cookie_id = request.cookies.get("_uid")
        try:
            user = await uow.users.get_one(id=cookie_id,role=self.role)
            return user
        except NotFound:
            raise Unauthorized()


class CheckRole:
    need_role_auth:str
    def __init__(self,need_role:str,role_auth_need:str):
        self.need_role =need_role
        self.need_role_auth = role_auth_need

    async def __call__(self,uow: UowDep,user = Depends(Authorization("user"))):
            try:
                await uow.projects_roles.get_one(user_id=user.dependency.id,
                    project_id=user.dependency.project_id,
                    role=self.need_role)
                return user
            except NotFound:
                raise Forbidden("У вас нет доступа")
