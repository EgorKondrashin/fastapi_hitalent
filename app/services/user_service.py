from typing import Annotated
from uuid import UUID

from fastapi.params import Depends

from app.integrations.postgres.dtos.user_dto import UserCreateDTO
from app.integrations.postgres.exceptions import UserEmailAlreadyExistsPostgres, UserNotFoundPostgres
from app.integrations.postgres.repositories.user_repository import UserRepository
from app.services.exceptions import UserEmailAlreadyExists, UserNotFound
from app.transports.handlers.users.models import UserCreateRequest, UserResponse


class UserService:
    def __init__(
        self,
        user_repository: Annotated[UserRepository, Depends()],
    ) -> None:
        self._user_repository = user_repository

    async def create_user(
        self,
        user_in: UserCreateRequest,
    ) -> UserResponse:
        try:
            user = await self._user_repository.add_one(user_in=UserCreateDTO(**user_in.model_dump()))
        except UserEmailAlreadyExistsPostgres as exc:
            raise UserEmailAlreadyExists from exc
        return UserResponse.model_validate(user, from_attributes=True)

    async def get_one_user(
        self,
        user_id: UUID,
    ) -> UserResponse:
        try:
            user = await self._user_repository.get_one(user_id=user_id)
        except UserNotFoundPostgres as exc:
            raise UserNotFound from exc
        return UserResponse.model_validate(user, from_attributes=True)

    async def delete_user(
        self,
        user_id: UUID,
    ) -> None:
        await self._user_repository.delete_user(user_id=user_id)
