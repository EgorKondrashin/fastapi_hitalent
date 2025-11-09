from enum import Enum
from uuid import UUID

from pydantic import Field, field_validator

from app.transports.models import BaseAPI


class StatusEnum(str, Enum):
    TODO = 'todo'
    IN_PROGRESS = 'in_progress'
    DONE = 'done'


class TaskCreateRequest(BaseAPI):
    title: str = Field(..., min_length=3, max_length=200)
    description: str
    status: StatusEnum = StatusEnum.TODO
    author_id: UUID
    assignee_id: UUID | None
    column_id: UUID | None
    sprint_id: UUID | None
    board_id: UUID | None
    group_id: UUID | None

    @classmethod
    @field_validator('title')
    def validate_title_length(
        cls,
        v: str,
    ) -> str:
        if len(v) < 3:  # noqa: PLR2004
            msg = 'Заголовок должен быть длинее 3 символов.'
            raise ValueError(msg)
        if len(v) > 200:  # noqa: PLR2004
            msg = 'Заголовок не должен превышать 200 символов.'
            raise ValueError(msg)
        return v

    @classmethod
    @field_validator('description')
    def validate_description(
        cls,
        v: str,
    ) -> str:
        if v and any(char in v for char in ['<', '>', 'script']):
            msg = 'Описание содержит недопустимые символы.'
            raise ValueError(msg)
        return v


class TaskResponse(BaseAPI):
    id: UUID
    title: str
    description: str
    status: StatusEnum
    author_id: UUID
    assignee_id: UUID | None
    column_id: UUID | None
    sprint_id: UUID | None
    board_id: UUID | None
    group_id: UUID | None


class TaskPartialUpdateRequest(BaseAPI):
    title: str | None = Field(..., min_length=3, max_length=200)
    description: str | None
    status: StatusEnum | None
    author_id: UUID | None
    assignee_id: UUID | None
    column_id: UUID | None
    sprint_id: UUID | None
    board_id: UUID | None
    group_id: UUID | None

    @classmethod
    @field_validator('title')
    def validate_title_length(
        cls,
        v: str,
    ) -> str:
        if v is not None and len(v) < 3:  # noqa: PLR2004
            msg = 'Заголовок должен быть длинее 3 символов.'
            raise ValueError(msg)
        return v


class TaskListResponse(BaseAPI):
    tasks: list[TaskResponse]
