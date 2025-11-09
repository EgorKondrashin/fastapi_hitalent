from uuid import UUID

from app.integrations.models import BaseDTO


class BoardCreateDTO(BaseDTO):
    name: str


class BoardResponseDTO(BaseDTO):
    id: UUID
    name: str
