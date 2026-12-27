import uuid
from sqlalchemy import Uuid, ForeignKey
from sqlalchemy.orm import Mapped,mapped_column
from src.database import Base


class Users(Base):
    __tablename__ = "users"
    id:Mapped[uuid.UUID] = mapped_column(Uuid,primary_key=True,default=uuid.uuid7)
    nickname:Mapped[str] = mapped_column(unique=True)
    description:Mapped[str] = mapped_column(nullable=True)
    email:Mapped[str] = mapped_column(nullable=True)
    password:Mapped[str] = mapped_column()
    role:Mapped[str] = mapped_column()
    project_id:Mapped[str] = mapped_column(ForeignKey("projects.id"),nullable=True)

