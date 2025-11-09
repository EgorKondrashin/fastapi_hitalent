from datetime import date
from uuid import UUID

from app.transports.models import BaseAPI


class SprintCreateRequest(BaseAPI):
    name: str
    start_date: date
    end_date: date


class SprintResponse(BaseAPI):
    id: UUID
    name: str
    start_date: date
    end_date: date
