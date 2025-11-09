from typing import Annotated
from uuid import UUID

from fastapi.params import Depends

from app.integrations.postgres.dtos.column_dto import ColumnCreateDTO
from app.integrations.postgres.exceptions import BoardNotExistentPostgres, ColumnNotFoundPostgres
from app.integrations.postgres.repositories.column_repository import ColumnRepository
from app.services.exceptions import BoardNotExistent, ColumnNotFound
from app.transports.handlers.clolumns.models import ColumnCreateRequest, ColumnResponse


class ColumnService:
    def __init__(
        self,
        column_repository: Annotated[ColumnRepository, Depends()],
    ) -> None:
        self._column_repository = column_repository

    async def create_column(
        self,
        column_in: ColumnCreateRequest,
    ) -> ColumnResponse:
        try:
            column = await self._column_repository.add_one(column_in=ColumnCreateDTO(**column_in.model_dump()))
        except BoardNotExistentPostgres as exc:
            raise BoardNotExistent from exc
        return ColumnResponse.model_validate(column, from_attributes=True)

    async def get_one_column(
        self,
        column_id: UUID,
    ) -> ColumnResponse:
        try:
            column = await self._column_repository.get_one(column_id=column_id)
        except ColumnNotFoundPostgres as exc:
            raise ColumnNotFound from exc
        return ColumnResponse.model_validate(column, from_attributes=True)

    async def delete_column(
        self,
        column_id: UUID,
    ) -> None:
        await self._column_repository.delete_column(column_id=column_id)
