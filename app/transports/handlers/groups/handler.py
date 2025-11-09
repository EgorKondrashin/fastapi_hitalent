from typing import Annotated
from uuid import UUID

from fastapi import APIRouter
from fastapi.params import Depends, Path
from starlette import status

from app.services.exceptions import GroupNameAlreadyExists, GroupNotFound
from app.services.group_service import GroupService
from app.transports.exceptions.exceptions import GroupNameAlreadyExistsError, GroupNotFoundError
from app.transports.handlers.groups.models import GroupCreateRequest, GroupResponse

router_groups = APIRouter(
    prefix='/groups',
    tags=['Группы'],
)


@router_groups.get('/{group_id}/')
async def get_group(
    group_service: Annotated[GroupService, Depends()],
    group_id: Annotated[str, Path],
) -> GroupResponse:
    try:
        return await group_service.get_one_group(group_id=UUID(group_id))
    except GroupNotFound as exc:
        raise GroupNotFoundError from exc


@router_groups.post(
    '/',
    status_code=status.HTTP_201_CREATED,
)
async def create_group(
    group_service: Annotated[GroupService, Depends()],
    group_in: GroupCreateRequest,
) -> GroupResponse:
    try:
        return await group_service.create_group(group_in=group_in)
    except GroupNameAlreadyExists as exc:
        raise GroupNameAlreadyExistsError from exc


@router_groups.delete(
    '/{group_id}/',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_group(
    group_service: Annotated[GroupService, Depends()],
    group_id: Annotated[str, Path],
) -> None:
    await group_service.delete_group(group_id=UUID(group_id))
