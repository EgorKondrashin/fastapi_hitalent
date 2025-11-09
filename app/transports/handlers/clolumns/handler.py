from typing import Annotated
from uuid import UUID

from fastapi import APIRouter
from fastapi.params import Depends, Path
from starlette import status

from app.services.column_service import ColumnService
from app.services.exceptions import BoardNotExistent, ColumnNotFound
from app.transports.exceptions.exceptions import BoardNotExistentError, ColumnNotFoundError
from app.transports.handlers.clolumns.models import ColumnCreateRequest, ColumnResponse

router_columns = APIRouter(
    prefix='/columns',
    tags=['Столбцы'],
)


@router_columns.get('/{column_id}/')
async def get_column(
    column_service: Annotated[ColumnService, Depends()],
    column_id: Annotated[str, Path],
) -> ColumnResponse:
    try:
        return await column_service.get_one_column(column_id=UUID(column_id))
    except ColumnNotFound as exc:
        raise ColumnNotFoundError from exc


@router_columns.post(
    '/',
    status_code=status.HTTP_201_CREATED,
)
async def create_column(
    column_service: Annotated[ColumnService, Depends()],
    column_in: ColumnCreateRequest,
) -> ColumnResponse:
    try:
        return await column_service.create_column(column_in=column_in)
    except BoardNotExistent as exc:
        raise BoardNotExistentError from exc


@router_columns.delete(
    '/{column_id}/',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_column(
    column_service: Annotated[ColumnService, Depends()],
    column_id: Annotated[str, Path],
) -> None:
    await column_service.delete_column(column_id=UUID(column_id))
