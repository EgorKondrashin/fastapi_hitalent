from typing import Annotated
from uuid import UUID

from fastapi.params import Depends

from app.integrations.postgres.dtos.sprint_dto import SprintCreateDTO
from app.integrations.postgres.exceptions import SprintNotFoundPostgres
from app.integrations.postgres.repositories.sprint_repository import SprintRepository
from app.services.exceptions import SprintNotFound
from app.transports.handlers.sprints.models import SprintCreateRequest, SprintResponse


class SprintService:
    def __init__(
        self,
        sprint_repository: Annotated[SprintRepository, Depends()],
    ) -> None:
        self._sprint_repository = sprint_repository

    async def create_sprint(
        self,
        sprint_in: SprintCreateRequest,
    ) -> SprintResponse:
        sprint = await self._sprint_repository.add_one(sprint_in=SprintCreateDTO(**sprint_in.model_dump()))
        return SprintResponse.model_validate(sprint, from_attributes=True)

    async def get_one_sprint(
        self,
        sprint_id: UUID,
    ) -> SprintResponse:
        try:
            sprint = await self._sprint_repository.get_one(sprint_id=sprint_id)
        except SprintNotFoundPostgres as exc:
            raise SprintNotFound from exc
        return SprintResponse.model_validate(sprint, from_attributes=True)

    async def delete_sprint(
        self,
        sprint_id: UUID,
    ) -> None:
        await self._sprint_repository.delete_sprint(sprint_id=sprint_id)
