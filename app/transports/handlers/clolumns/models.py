from uuid import UUID

from app.transports.models import BaseAPI


class ColumnCreateRequest(BaseAPI):
    name: str
    board_id: UUID


class ColumnResponse(BaseAPI):
    id: UUID
    name: str
    board_id: UUID
