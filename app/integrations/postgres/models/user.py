from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.integrations.postgres.models.base import BaseModel
from app.integrations.postgres.models.mixins.mixins import CreatedAtMixin, UuidPkMixin

if TYPE_CHECKING:
    from app.integrations.postgres.models.task import TaskModel


class UserModel(
    BaseModel,
    UuidPkMixin,
    CreatedAtMixin,
):
    __tablename__ = 'users'
    full_name: Mapped[str] = mapped_column(
        String(100),
        comment='Имя и фамилия пользователя.',
    )
    email: Mapped[str] = mapped_column(
        String(120),
        unique=True,
        comment='Электронная почта пользователя.',
    )
    task_watching: Mapped[list['TaskModel']] = relationship(
        secondary='task_watchers',
        back_populates='watchers',
    )
    task_executoring: Mapped[list['TaskModel']] = relationship(
        secondary='task_executors',
        back_populates='executors',
    )
