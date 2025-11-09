from uuid import UUID

from app.integrations.models import BaseDTO


class GroupCreateDTO(BaseDTO):
    name: str


class GroupResponseDTO(BaseDTO):
    id: UUID
    name: str
