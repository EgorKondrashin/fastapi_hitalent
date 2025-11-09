from uuid import UUID

from app.integrations.models import BaseDTO


class ColumnCreateDTO(BaseDTO):
    name: str
    board_id: UUID


class ColumnResponseDTO(BaseDTO):
    id: UUID
    name: str
    board_id: UUID
