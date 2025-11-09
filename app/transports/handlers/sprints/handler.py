from typing import Annotated
from uuid import UUID

from fastapi import APIRouter
from fastapi.params import Depends, Path
from starlette import status

from app.services.exceptions import SprintNotFound
from app.services.sprint_service import SprintService
from app.transports.exceptions.exceptions import SprintNotFoundError
from app.transports.handlers.sprints.models import SprintCreateRequest, SprintResponse

router_sprints = APIRouter(
    prefix='/sprints',
    tags=['Спринты'],
)


@router_sprints.get('/{sprint_id}')
async def get_sprint(
    sprint_service: Annotated[SprintService, Depends()],
    sprint_id: Annotated[str, Path],
) -> SprintResponse:
    try:
        return await sprint_service.get_one_sprint(sprint_id=UUID(sprint_id))
    except SprintNotFound as exc:
        raise SprintNotFoundError from exc


@router_sprints.post(
    '/',
    status_code=status.HTTP_201_CREATED,
)
async def create_sprint(
    sprint_service: Annotated[SprintService, Depends()],
    sprint_in: SprintCreateRequest,
) -> SprintResponse:
    return await sprint_service.create_sprint(sprint_in=sprint_in)


@router_sprints.delete(
    '/{sprint_id}',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_sprint(
    sprint_service: Annotated[SprintService, Depends()],
    sprint_id: Annotated[str, Path],
) -> None:
    await sprint_service.delete_sprint(sprint_id=UUID(sprint_id))
