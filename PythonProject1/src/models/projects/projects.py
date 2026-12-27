import uuid

from sqlalchemy import Uuid, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from src.database import Base


class Projects(Base):
    __tablename__ = "projects"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid7
    )
    project_name:Mapped[str] = mapped_column()
    project_description:Mapped[str] = mapped_column()
    author:Mapped[str] = mapped_column(ForeignKey("users.id"))
