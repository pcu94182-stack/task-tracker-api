from fastapi import APIRouter, Depends
from src.exceptions import Forbidden
from src.core.depends import UowDep, Authorization,CheckRole
from src.schemas.projects import CreateProjectSchema, AddUserToProject
from src.schemas.users import Response

router = APIRouter(tags=["projects"],prefix="/projects")

@router.post("/")
async def create_project(uow:UowDep,project_schema:CreateProjectSchema,
    user =  Depends(Authorization("user"))):
    project = await uow.projects.add(**project_schema.model_dump(),author=user.id)
    await uow.projects_roles.add(project_id=project.id,user_id=user.id,role="admin")
    await uow.users.update({"id":user.id},project_id=project.id)
    await uow.commit()
    return project_schema.model_dump()



@router.get("/")
async def get_my_project(uow:UowDep,user = Depends(Authorization("user"))):
    my_project= await uow.projects.get_one(id=user.project_id)
    return my_project

@router.post("/{project_id}/members")
async def add_project_member(project_id: str,
    uow:UowDep,
    add_user_schema:AddUserToProject,
    user = Depends(CheckRole("admin","user"))):
    if user.project_id == project_id:
        await uow.users.update(add_user_schema.model_dump(),project_id=project_id)
        await uow.commit()
    else:
        raise Forbidden("У вас нет досупа")
    return Response(message="Пользователь добавлен в проект",uuid=user.id)


@router.delete("/{project_id}")
async def remove_project(project_id: str,
    uow:UowDep,
    user = Depends(CheckRole("admin","user"))):
        if user.project_id == project_id:
            await uow.projects.delete(id=project_id)
            await uow.commit()
        else:
            raise Forbidden("У вас нет досупа")
        return Response(message="Данные успешно удалены",uuid=user.id)