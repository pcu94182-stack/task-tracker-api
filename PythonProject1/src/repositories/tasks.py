from src.models.tasks import Tasks
from src.repositories.base import BaseRepository


class TasksRepository(BaseRepository,table=Tasks):
    pass