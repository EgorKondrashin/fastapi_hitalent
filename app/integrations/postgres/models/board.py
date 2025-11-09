from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.integrations.postgres.models.base import BaseModel
from app.integrations.postgres.models.mixins.mixins import UuidPkMixin


class BoardModel(
    BaseModel,
    UuidPkMixin,
):
    __tablename__ = 'boards'
    name: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        comment='Название доски.',
    )
