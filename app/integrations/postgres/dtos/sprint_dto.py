from datetime import date
from uuid import UUID

from app.integrations.models import BaseDTO


class SprintCreateDTO(BaseDTO):
    name: str
    start_date: date
    end_date: date


class SprintResponseDTO(BaseDTO):
    id: UUID
    name: str
    start_date: date
    end_date: date
