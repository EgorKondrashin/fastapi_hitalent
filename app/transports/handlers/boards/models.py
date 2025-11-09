from uuid import UUID

from app.transports.models import BaseAPI


class BoardCreateRequest(BaseAPI):
    name: str


class BoardResponse(BaseAPI):
    id: UUID
    name: str
