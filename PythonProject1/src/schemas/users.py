from fastapi import Query
from pydantic import BaseModel, EmailStr




class SearchSchema(BaseModel):
    nickname: str | None = Query(None)
    uuid: str | None = Query(None)


class UpdateSchema(BaseModel):
    nickname: str | None = None
    description: str | None = None


class PutSchema(BaseModel):
    nickname: str
    description: str


class AuthModel(BaseModel):
    nickname: str
    password: str



class RegisterModel(AuthModel):
    email: EmailStr


class Response(BaseModel):
    message: str
    uuid: str