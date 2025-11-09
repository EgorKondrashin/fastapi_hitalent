from typing import Annotated
from uuid import UUID

from fastapi import APIRouter
from fastapi.params import Depends, Path
from starlette import status

from app.services.board_service import BoardService
from app.services.exceptions import BoardNameAlreadyExists, BoardNotFound
from app.transports.exceptions.exceptions import BoardNameAlreadyExistsError, BoardNotFoundError
from app.transports.handlers.boards.models import BoardCreateRequest, BoardResponse

router_boards = APIRouter(
    prefix='/boards',
    tags=['Доски'],
)


@router_boards.get('/{board_id}/')
async def get_board(
    board_service: Annotated[BoardService, Depends()],
    board_id: Annotated[str, Path],
) -> BoardResponse:
    try:
        return await board_service.get_one_board(board_id=UUID(board_id))
    except BoardNotFound as exc:
        raise BoardNotFoundError from exc


@router_boards.post(
    '/',
    status_code=status.HTTP_201_CREATED,
)
async def create_board(
    board_service: Annotated[BoardService, Depends()],
    board_in: BoardCreateRequest,
) -> BoardResponse:
    try:
        return await board_service.create_board(board_in=board_in)
    except BoardNameAlreadyExists as exc:
        raise BoardNameAlreadyExistsError from exc


@router_boards.delete(
    '/{board_id}/',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_board(
    board_service: Annotated[BoardService, Depends()],
    board_id: Annotated[str, Path],
) -> None:
    await board_service.delete_board(board_id=UUID(board_id))
