from typing import Annotated
from uuid import UUID

from fastapi.params import Depends

from app.integrations.postgres.dtos.task_dto import TaskCreateDTO, TaskPartialUpdateDTO
from app.integrations.postgres.exceptions import (
    BoardNotFoundPostgres,
    ColumnNotFoundPostgres,
    GroupNotFoundPostgres,
    SprintNotFoundPostgres,
    TaskNotFoundPostgres,
    UserNotExistentPostgres,
    UserNotFoundPostgres,
)
from app.integrations.postgres.repositories.task_repository import TaskRepository
from app.services.exceptions import (
    BoardNotFound,
    ColumnNotFound,
    GroupNotFound,
    SprintNotFound,
    TaskNotFound,
    UserNotExistent,
    UserNotFound,
)
from app.transports.handlers.tasks.models import (
    StatusEnum,
    TaskCreateRequest,
    TaskListResponse,
    TaskPartialUpdateRequest,
    TaskResponse,
)


class TaskService:
    def __init__(
        self,
        task_repository: Annotated[TaskRepository, Depends()],
    ) -> None:
        self._task_repository = task_repository

    async def create_task(
        self,
        task_in: TaskCreateRequest,
    ) -> TaskResponse:
        try:
            task = await self._task_repository.add_one(task_in=TaskCreateDTO(**task_in.model_dump()))
        except UserNotFoundPostgres as exc:
            raise UserNotFound from exc
        except UserNotExistentPostgres as exc:
            raise UserNotExistent from exc
        except ColumnNotFoundPostgres as exc:
            raise ColumnNotFound from exc
        except SprintNotFoundPostgres as exc:
            raise SprintNotFound from exc
        except BoardNotFoundPostgres as exc:
            raise BoardNotFound from exc
        except GroupNotFoundPostgres as exc:
            raise GroupNotFound from exc
        return TaskResponse.model_validate(task, from_attributes=True)

    async def get_one_task(
        self,
        task_id: UUID,
    ) -> TaskResponse:
        try:
            task = await self._task_repository.get_one(task_id=task_id)
        except TaskNotFoundPostgres as exc:
            raise TaskNotFound from exc
        return TaskResponse.model_validate(task, from_attributes=True)

    async def delete_task(
        self,
        task_id: UUID,
    ) -> None:
        await self._task_repository.delete_task(task_id=task_id)

    async def get_tasks(
        self,
        author_id: list[UUID] | None,
        assignee_id: list[UUID] | None,
        status_filter: list[StatusEnum] | None,
    ) -> TaskListResponse:
        try:
            tasks = await self._task_repository.get_tasks_by_filter_all(
                author_id=author_id,
                assignee_id=assignee_id,
                status_filter=status_filter,
            )
        except TaskNotFoundPostgres as exc:
            raise TaskNotFound from exc
        return TaskListResponse.model_validate(tasks, from_attributes=True)

    async def task_partial_update(
        self,
        task_id: UUID,
        task_update: TaskPartialUpdateRequest,
    ) -> TaskResponse:
        try:
            updated_task = await self._task_repository.update_task(
                task_id=task_id,
                task_update=TaskPartialUpdateDTO(**task_update.model_dump()),
            )
        except TaskNotFoundPostgres as exc:
            raise TaskNotFound from exc
        return TaskResponse.model_validate(updated_task, from_attributes=True)
