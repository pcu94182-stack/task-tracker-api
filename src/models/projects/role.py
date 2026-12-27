import uuid

from sqlalchemy import Uuid, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from src.database import Base


class ProjectsRole(Base):
    __tablename__ = "projects_role"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid7
    )
    project_id:Mapped[str] = mapped_column(ForeignKey("projects.id"))
    user_id:Mapped[str] = mapped_column(ForeignKey("users.id"))
    role:Mapped[str] = mapped_column()
