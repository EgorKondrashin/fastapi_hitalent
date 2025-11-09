from uuid import UUID

from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError

from app.integrations.postgres.dtos.column_dto import ColumnCreateDTO, ColumnResponseDTO
from app.integrations.postgres.exceptions import BoardNotExistentPostgres, ColumnNotFoundPostgres
from app.integrations.postgres.models.column import ColumnModel
from app.integrations.postgres.repositories.base_repository import BaseRepository
from app.utils.integrations.postgres.base_exception import sqlalchemy_error_handle


class ColumnRepository(BaseRepository):
    @sqlalchemy_error_handle
    async def add_one(
        self,
        column_in: ColumnCreateDTO,
    ) -> ColumnResponseDTO:
        column = ColumnModel(**column_in.model_dump())
        self._session.add(column)
        try:
            await self._session.flush()
            await self._session.refresh(column)
        except IntegrityError as exc:
            await self._session.rollback()
            raise BoardNotExistentPostgres from exc
        return ColumnResponseDTO.model_validate(column, from_attributes=True)

    @sqlalchemy_error_handle
    async def get_one(
        self,
        column_id: UUID,
    ) -> ColumnResponseDTO:
        stmt = select(ColumnModel).where(ColumnModel.id == column_id)
        column = await self._session.scalar(stmt)
        if column is None:
            raise ColumnNotFoundPostgres
        return ColumnResponseDTO.model_validate(column, from_attributes=True)

    @sqlalchemy_error_handle
    async def delete_column(
        self,
        column_id: UUID,
    ) -> None:
        stmt = delete(ColumnModel).where(ColumnModel.id == column_id)
        await self._session.execute(stmt)
        await self._session.flush()
