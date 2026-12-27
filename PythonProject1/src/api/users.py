from fastapi import APIRouter, Depends
from fastapi.responses import RedirectResponse

from src.core.depends import UowDep, Authorization
from src.schemas.users import SearchSchema, UpdateSchema, PutSchema

router = APIRouter(prefix="/users",tags=["users"])

@router.get("/",dependencies=[Depends(Authorization("user"))])
async def all_users(uow:UowDep,search_model:SearchSchema = Depends(SearchSchema)):
    all_users = await uow.users.get_all(**search_model.model_dump(exclude_none=True))
    return all_users

@router.get("/me")
async def current_user(user:Authorization = Depends(Authorization("user"))):
    return user

@router.patch("/me")
async def update_user(uow:UowDep,update_schema:UpdateSchema,user = Depends(Authorization("user"))):
    await uow.users.update({"id":user.id},**update_schema.model_dump(exclude_none=True))
    await uow.commit()
    return RedirectResponse("/users/me",status_code=303)

@router.put("/me")
async def update_user(uow:UowDep,update_schema:PutSchema,user = Depends(Authorization("user"))):
    await uow.users.update({"id":user.id},**update_schema.model_dump())
    await uow.commit()
    return RedirectResponse("/users/me",status_code=303)