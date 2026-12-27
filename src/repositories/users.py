from src.models.users import Users
from src.repositories.base import BaseRepository


class UsersRepository(BaseRepository,table=Users):
    pass