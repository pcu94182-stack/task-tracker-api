from pydantic import BaseModel, EmailStr


class CreateProjectSchema(BaseModel):
    project_name:str
    project_description:str


class AddUserToProject(BaseModel):
    nickname: str