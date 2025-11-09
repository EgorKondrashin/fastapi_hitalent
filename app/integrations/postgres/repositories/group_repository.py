from uuid import UUID

from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError

from app.integrations.postgres.dtos.group_dto import GroupCreateDTO, GroupResponseDTO
from app.integrations.postgres.exceptions import GroupNameAlreadyExistsPostgres, GroupNotFoundPostgres
from app.integrations.postgres.models.group import GroupModel
from app.integrations.postgres.repositories.base_repository import BaseRepository
from app.utils.integrations.postgres.base_exception import sqlalchemy_error_handle


class GroupRepository(BaseRepository):
    @sqlalchemy_error_handle
    async def add_one(
        self,
        group_in: GroupCreateDTO,
    ) -> GroupResponseDTO:
        group = GroupModel(**group_in.model_dump())
        self._session.add(group)
        try:
            await self._session.flush()
            await self._session.refresh(group)
        except IntegrityError as exc:
            await self._session.rollback()
            raise GroupNameAlreadyExistsPostgres from exc
        return GroupResponseDTO.model_validate(group, from_attributes=True)

    @sqlalchemy_error_handle
    async def get_one(
        self,
        group_id: UUID,
    ) -> GroupResponseDTO:
        stmt = select(GroupModel).where(GroupModel.id == group_id)
        group = await self._session.scalar(stmt)
        if group is None:
            raise GroupNotFoundPostgres
        return GroupResponseDTO.model_validate(group, from_attributes=True)

    @sqlalchemy_error_handle
    async def delete_group(
        self,
        group_id: UUID,
    ) -> None:
        stmt = delete(GroupModel).where(GroupModel.id == group_id)
        await self._session.execute(stmt)
        await self._session.flush()
