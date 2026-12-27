from src.models.projects.projects import Projects
from src.repositories.base import BaseRepository


class ProjectRepository(BaseRepository,table=Projects):
   pass