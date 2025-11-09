from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.integrations.postgres.models.base import BaseModel
from app.integrations.postgres.models.mixins.mixins import UuidPkMixin


class GroupModel(
    BaseModel,
    UuidPkMixin,
):
    __tablename__ = 'groups'
    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        comment='Название группы.',
    )
