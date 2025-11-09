from uuid import UUID

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.integrations.postgres.models.base import BaseModel
from app.integrations.postgres.models.mixins.mixins import UuidPkMixin


class ColumnModel(
    BaseModel,
    UuidPkMixin,
):
    __tablename__ = 'columns'
    name: Mapped[str] = mapped_column(
        String(100),
        comment='Название столбца.',
    )
    board_id: Mapped[UUID] = mapped_column(
        ForeignKey('boards.id'),
        comment='Внешний ключ с таблицей boards.',
    )
