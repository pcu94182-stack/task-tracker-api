import inspect
from http.client import HTTPException, responses
from typing import Any

from sqlalchemy import select, update, delete, insert
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import Base
from src.exceptions import NotFound


class BaseRepository:
    _table_cls:type[Base]

    def __getattribute__(self, name: str, /) -> Any:
        attribute = super().__getattribute__(name)

        if inspect.iscoroutinefunction(attribute) and not name.startswith("__"):
            async def async_wrapper(*args, **kwargs):
                attr = await attribute(*args, **kwargs)
                if attr is None:
                    raise NotFound
                return attr

            return async_wrapper
        return attribute




    def __init_subclass__(cls,table,**kwargs):
        super().__init_subclass__(**kwargs)

        cls.__table_cls = table
        return cls

    def __init__(self, session):
        self.session:AsyncSession = session



    async def add(self,**kwargs):
        stmt = insert(self.__table_cls).values(**kwargs).returning(self.__table_cls)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_one(self, **filter_by):
        query = select(self.__table_cls).filter_by(**filter_by)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def all(self):
        query = select(self.__table_cls)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def get_all(self, **filter_by):
        query = select(self.__table_cls).filter_by(**filter_by)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def update(self, filter_by: dict, **values):
        stmt = (
            update(self.__table_cls)
            .filter_by(**filter_by)
            .values(**values)
            .returning(self.__table_cls)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def delete(self, **filter_by):
        stmt = (
            delete(self.__table_cls)
            .filter_by(**filter_by)
            .returning(self.__table_cls)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()




