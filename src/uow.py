from src.repositories.projects import ProjectRepository
from src.repositories.role import ProjectRolesRepository
from src.repositories.tasks import TasksRepository
from src.repositories.users import UsersRepository

from types import TracebackType


class UnitOfWork:

    def __init__(self,session_factory):
        self.session_factory = session_factory

    async def __aenter__(self):
        self.session = self.session_factory()
        self.users = UsersRepository(self.session)
        self.tasks = TasksRepository(self.session)
        self.projects = ProjectRepository(self.session)
        self.projects_roles = ProjectRolesRepository(self.session)
        return self

    async def __aexit__(self, exc_type: type[BaseException] | None,
        exc_val: BaseException | None, exc_tb: TracebackType | None):
        if exc_val is not None:
            await self.session.rollback()
        await self.session.close()

    async def commit(self):
        await self.session.commit()