from uuid import UUID

from sqlalchemy import delete, select

from app.integrations.postgres.dtos.sprint_dto import SprintCreateDTO, SprintResponseDTO
from app.integrations.postgres.exceptions import SprintNotFoundPostgres
from app.integrations.postgres.models.sprint import SprintModel
from app.integrations.postgres.repositories.base_repository import BaseRepository
from app.utils.integrations.postgres.base_exception import sqlalchemy_error_handle


class SprintRepository(BaseRepository):
    @sqlalchemy_error_handle
    async def add_one(
        self,
        sprint_in: SprintCreateDTO,
    ) -> SprintResponseDTO:
        sprint = SprintModel(**sprint_in.model_dump())
        self._session.add(sprint)
        await self._session.flush()
        await self._session.refresh(sprint)
        return SprintResponseDTO.model_validate(sprint, from_attributes=True)

    @sqlalchemy_error_handle
    async def get_one(
        self,
        sprint_id: UUID,
    ) -> SprintResponseDTO:
        stmt = select(SprintModel).where(SprintModel.id == sprint_id)
        sprint = await self._session.scalar(stmt)
        if sprint is None:
            raise SprintNotFoundPostgres
        return SprintResponseDTO.model_validate(sprint, from_attributes=True)

    @sqlalchemy_error_handle
    async def delete_sprint(
        self,
        sprint_id: UUID,
    ) -> None:
        stmt = delete(SprintModel).where(SprintModel.id == sprint_id)
        await self._session.execute(stmt)
        await self._session.flush()
