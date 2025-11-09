from typing import Annotated
from uuid import UUID

from fastapi.params import Depends

from app.integrations.postgres.dtos.board_dto import BoardCreateDTO
from app.integrations.postgres.exceptions import BoardNameAlreadyExistsPostgres, BoardNotFoundPostgres
from app.integrations.postgres.repositories.board_repository import BoardRepository
from app.services.exceptions import BoardNameAlreadyExists, BoardNotFound
from app.transports.handlers.boards.models import BoardCreateRequest, BoardResponse


class BoardService:
    def __init__(
        self,
        board_repository: Annotated[BoardRepository, Depends()],
    ) -> None:
        self._board_repository = board_repository

    async def create_board(
        self,
        board_in: BoardCreateRequest,
    ) -> BoardResponse:
        try:
            board = await self._board_repository.add_one(board_in=BoardCreateDTO(**board_in.model_dump()))
        except BoardNameAlreadyExistsPostgres as exc:
            raise BoardNameAlreadyExists from exc
        return BoardResponse.model_validate(board, from_attributes=True)

    async def get_one_board(
        self,
        board_id: UUID,
    ) -> BoardResponse:
        try:
            board = await self._board_repository.get_one(board_id=board_id)
        except BoardNotFoundPostgres as exc:
            raise BoardNotFound from exc
        return BoardResponse.model_validate(board, from_attributes=True)

    async def delete_board(
        self,
        board_id: UUID,
    ) -> None:
        await self._board_repository.delete_board(board_id=board_id)
