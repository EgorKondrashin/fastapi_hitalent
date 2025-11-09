from uuid import UUID

from pydantic import EmailStr

from app.integrations.models import BaseDTO


class UserCreateDTO(BaseDTO):
    full_name: str
    email: EmailStr


class UserResponseDTO(BaseDTO):
    id: UUID
    full_name: str
    email: EmailStr
