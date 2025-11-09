from typing import Annotated
from uuid import UUID

from fastapi.params import Depends

from app.integrations.postgres.dtos.group_dto import GroupCreateDTO
from app.integrations.postgres.exceptions import GroupNameAlreadyExistsPostgres, GroupNotFoundPostgres
from app.integrations.postgres.repositories.group_repository import GroupRepository
from app.services.exceptions import GroupNameAlreadyExists, GroupNotFound
from app.transports.handlers.groups.models import GroupCreateRequest, GroupResponse


class GroupService:
    def __init__(
        self,
        group_repository: Annotated[GroupRepository, Depends()],
    ) -> None:
        self._group_repository = group_repository

    async def create_group(
        self,
        group_in: GroupCreateRequest,
    ) -> GroupResponse:
        try:
            group = await self._group_repository.add_one(group_in=GroupCreateDTO(**group_in.model_dump()))
        except GroupNameAlreadyExistsPostgres as exc:
            raise GroupNameAlreadyExists from exc
        return GroupResponse.model_validate(group, from_attributes=True)

    async def get_one_group(
        self,
        group_id: UUID,
    ) -> GroupResponse:
        try:
            group = await self._group_repository.get_one(group_id=group_id)
        except GroupNotFoundPostgres as exc:
            raise GroupNotFound from exc
        return GroupResponse.model_validate(group, from_attributes=True)

    async def delete_group(
        self,
        group_id: UUID,
    ) -> None:
        await self._group_repository.delete_group(group_id=group_id)
