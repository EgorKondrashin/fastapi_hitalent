from uuid import UUID

from app.transports.models import BaseAPI


class GroupCreateRequest(BaseAPI):
    name: str


class GroupResponse(BaseAPI):
    id: UUID
    name: str
