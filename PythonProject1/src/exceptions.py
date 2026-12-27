from typing import Annotated, Any, Mapping

from annotated_doc import Doc
from fastapi import HTTPException


class BaseHTTPException(HTTPException):
    status_code:int = 500
    _detail = "Ошибка сервера"

    def __init__(self,detail = None):
        if detail is None:
            super().__init__(status_code=self.status_code,detail=self._detail)
        else:
            super().__init__(self.status_code,detail)

class Unauthorized(BaseHTTPException):
    status_code:int = 401
    _detail = "Не авторизован"

class NotFound(BaseHTTPException):
    status_code:int = 404
    _detail = "Данные не найдены"


class Forbidden(BaseHTTPException):
    status_code:int = 403
    _detail = "Нет доступа"


