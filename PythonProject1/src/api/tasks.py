from fastapi import APIRouter, Depends
from starlette import status
from src.schemas.tasks import PathUpdateTaskStateSchema

from src.schemas.tasks import CreateTaskSchema,UpdateTaskStateSchema
from src.core.depends import UowDep, CheckRole
from src.schemas.users import Response

router = APIRouter(prefix="/tasks",tags=["tasks"])


@router.post("/",status_code=status.HTTP_201_CREATED)
async def create_task(uow:UowDep,
    task_add_schema:CreateTaskSchema,
    user=Depends(CheckRole("admin","user"))):
    await uow.tasks.add(**task_add_schema.model_dump(),author=user.id,project_id=user.project_id)
    await uow.commit()
    return Response(message="Задание создано",uuid=user.id)

@router.get("/")
async def read_tasks(uow:UowDep,user=Depends(CheckRole("admin","user"))):
    all_tasks = await uow.tasks.get_all(project_id=user.project_id)
    return all_tasks

@router.get("/{task_id}")
async def get_task_by_id(uow:UowDep
    ,task_id:str,
    user=Depends(CheckRole("admin","user"))):
    task = await uow.tasks.get_one(task_id=task_id,project_id=user.project_id)
    return task

@router.put("/{task_id}")
async def update_task_state(uow:UowDep,
    task_id:str,
    update_schema:UpdateTaskStateSchema,
    user=Depends(CheckRole("admin","user"))):
    task_updated = await uow.tasks.update(id=task_id,project_id=user.project_id,**update_schema.model_dump())
    await uow.commit()
    return task_updated


@router.patch("/{task_id}")
async def update_task_state(uow:UowDep,
    task_id:str,
    update_schema:PathUpdateTaskStateSchema,
    user=Depends(CheckRole("admin","user"))):
    task_updated = await uow.tasks.update(id=task_id,project_id=user.project_id,**update_schema.model_dump(exclude_none=True))
    await uow.commit()
    return task_updated

