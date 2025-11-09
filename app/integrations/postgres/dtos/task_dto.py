from enum import Enum
from uuid import UUID

from app.integrations.models import BaseDTO


class StatusEnum(str, Enum):
    TODO = 'todo'
    IN_PROGRESS = 'in_progress'
    DONE = 'done'


class TaskCreateDTO(BaseDTO):
    title: str
    description: str
    status: StatusEnum = StatusEnum.TODO
    author_id: UUID
    assignee_id: UUID | None
    column_id: UUID | None
    sprint_id: UUID | None
    board_id: UUID | None
    group_id: UUID | None


class TaskResponseDTO(BaseDTO):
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


class TaskPartialUpdateDTO(BaseDTO):
    title: str | None
    description: str | None
    status: StatusEnum | None
    author_id: UUID | None
    assignee_id: UUID | None
    column_id: UUID | None
    sprint_id: UUID | None
    board_id: UUID | None
    group_id: UUID | None


class TaskListResponseDTO(BaseDTO):
    tasks: list[TaskResponseDTO]
