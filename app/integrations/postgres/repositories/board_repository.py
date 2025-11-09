from uuid import UUID

from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError

from app.integrations.postgres.dtos.board_dto import BoardCreateDTO, BoardResponseDTO
from app.integrations.postgres.exceptions import BoardNameAlreadyExistsPostgres, BoardNotFoundPostgres
from app.integrations.postgres.models.board import BoardModel
from app.integrations.postgres.repositories.base_repository import BaseRepository
from app.utils.integrations.postgres.base_exception import sqlalchemy_error_handle


class BoardRepository(BaseRepository):
    @sqlalchemy_error_handle
    async def add_one(
        self,
        board_in: BoardCreateDTO,
    ) -> BoardResponseDTO:
        board = BoardModel(**board_in.model_dump())
        self._session.add(board)
        try:
            await self._session.flush()
            await self._session.refresh(board)
        except IntegrityError as exc:
            await self._session.rollback()
            raise BoardNameAlreadyExistsPostgres from exc
        return BoardResponseDTO.model_validate(board, from_attributes=True)

    @sqlalchemy_error_handle
    async def get_one(
        self,
        board_id: UUID,
    ) -> BoardResponseDTO:
        stmt = select(BoardModel).where(BoardModel.id == board_id)
        board = await self._session.scalar(stmt)
        if board is None:
            raise BoardNotFoundPostgres
        return BoardResponseDTO.model_validate(board, from_attributes=True)

    @sqlalchemy_error_handle
    async def delete_board(
        self,
        board_id: UUID,
    ) -> None:
        stmt = delete(BoardModel).where(BoardModel.id == board_id)
        await self._session.execute(stmt)
        await self._session.flush()
