from src.repositories.base import BaseRepository
from src.models.projects.role import ProjectsRole

class ProjectRolesRepository(BaseRepository,table=ProjectsRole):
    pass