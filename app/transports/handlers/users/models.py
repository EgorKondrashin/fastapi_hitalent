from uuid import UUID

from pydantic import EmailStr

from app.transports.models import BaseAPI


class UserCreateRequest(BaseAPI):
    full_name: str
    email: EmailStr


class UserResponse(BaseAPI):
    id: UUID
    full_name: str
    email: EmailStr
