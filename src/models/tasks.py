import uuid
from sqlalchemy import Uuid, ForeignKey
from sqlalchemy.orm import Mapped,mapped_column
from src.database import Base



class Tasks(Base):
    __tablename__ = 'tasks'

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid7
    )

    task:Mapped[str] = mapped_column()
    state:Mapped[str] = mapped_column(default="no_completed")
    description:Mapped[str] = mapped_column()
    project_id:Mapped[str] = mapped_column(ForeignKey('projects.id'))
    author:Mapped[str] = mapped_column(ForeignKey('users.id'))

