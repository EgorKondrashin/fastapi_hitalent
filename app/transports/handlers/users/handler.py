from typing import Annotated
from uuid import UUID

from fastapi import APIRouter
from fastapi.params import Depends, Path
from starlette import status

from app.services.exceptions import UserEmailAlreadyExists, UserNotFound
from app.services.user_service import UserService
from app.transports.exceptions.exceptions import UserEmailAlreadyExistsError, UserNotFoundError
from app.transports.handlers.users.models import UserCreateRequest, UserResponse

router_users = APIRouter(
    prefix='/users',
    tags=['Пользователи'],
)


@router_users.get('/{user_id}')
async def get_user(
    user_service: Annotated[UserService, Depends()],
    user_id: Annotated[str, Path],
) -> UserResponse:
    try:
        return await user_service.get_one_user(user_id=UUID(user_id))
    except UserNotFound as exc:
        raise UserNotFoundError from exc


@router_users.post(
    '/',
    status_code=status.HTTP_201_CREATED,
)
async def create_user(
    user_service: Annotated[UserService, Depends()],
    user_in: UserCreateRequest,
) -> UserResponse:
    try:
        return await user_service.create_user(user_in=user_in)
    except UserEmailAlreadyExists as exc:
        raise UserEmailAlreadyExistsError from exc


@router_users.delete(
    '/{user_id}',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_user(
    user_service: Annotated[UserService, Depends()],
    user_id: Annotated[str, Path],
) -> None:
    await user_service.delete_user(user_id=UUID(user_id))
