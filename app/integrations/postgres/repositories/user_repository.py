from uuid import UUID

from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError

from app.integrations.postgres.dtos.user_dto import UserCreateDTO, UserResponseDTO
from app.integrations.postgres.exceptions import UserEmailAlreadyExistsPostgres, UserNotFoundPostgres
from app.integrations.postgres.models.user import UserModel
from app.integrations.postgres.repositories.base_repository import BaseRepository
from app.utils.integrations.postgres.base_exception import sqlalchemy_error_handle


class UserRepository(BaseRepository):
    @sqlalchemy_error_handle
    async def add_one(
        self,
        user_in: UserCreateDTO,
    ) -> UserResponseDTO:
        user = UserModel(**user_in.model_dump())
        self._session.add(user)
        try:
            await self._session.flush()
            await self._session.refresh(user)
        except IntegrityError as exc:
            await self._session.rollback()
            raise UserEmailAlreadyExistsPostgres from exc
        return UserResponseDTO.model_validate(user, from_attributes=True)

    @sqlalchemy_error_handle
    async def get_one(
        self,
        user_id: UUID,
    ) -> UserResponseDTO:
        stmt = select(UserModel).where(UserModel.id == user_id)
        user = await self._session.scalar(stmt)
        if user is None:
            raise UserNotFoundPostgres
        return UserResponseDTO.model_validate(user, from_attributes=True)

    @sqlalchemy_error_handle
    async def delete_user(
        self,
        user_id: UUID,
    ) -> None:
        stmt = delete(UserModel).where(UserModel.id == user_id)
        await self._session.execute(stmt)
        await self._session.flush()
