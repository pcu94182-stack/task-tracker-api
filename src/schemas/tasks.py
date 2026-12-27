from pydantic import BaseModel, Field


class CreateTaskSchema(BaseModel):
    task:str
    description:str

class UpdateTaskStateSchema(CreateTaskSchema):
    state:str


class PathUpdateTaskStateSchema(BaseModel):
    task:str |  None = None
    description:str | None= None
    state:str | None = None