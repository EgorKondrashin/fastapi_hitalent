from typing import Annotated
from uuid import UUID

from fastapi import APIRouter
from fastapi.params import Depends, Path, Query
from starlette import status

from app.services.exceptions import (
    BoardNotFound,
    ColumnNotFound,
    GroupNotFound,
    SprintNotFound,
    TaskNotFound,
    UserNotExistent,
    UserNotFound,
)
from app.services.task_service import TaskService
from app.transports.exceptions.exceptions import (
    BoardNotFoundError,
    ColumnNotFoundError,
    GroupNotFoundError,
    SprintNotFoundError,
    TaskNotFoundError,
    UserNotExistentError,
    UserNotFoundError,
)
from app.transports.handlers.tasks.models import (
    StatusEnum,
    TaskCreateRequest,
    TaskListResponse,
    TaskPartialUpdateRequest,
    TaskResponse,
)

router_tasks = APIRouter(
    prefix='/tasks',
    tags=['Задачи'],
)


@router_tasks.get('/{task_id}')
async def get_task(
    task_service: Annotated[TaskService, Depends()],
    task_id: Annotated[str, Path],
) -> TaskResponse:
    try:
        return await task_service.get_one_task(task_id=UUID(task_id))
    except TaskNotFound as exc:
        raise TaskNotFoundError from exc


@router_tasks.post(
    '/',
    status_code=status.HTTP_201_CREATED,
)
async def create_task(
    task_service: Annotated[TaskService, Depends()],
    task_in: TaskCreateRequest,
) -> TaskResponse:
    try:
        return await task_service.create_task(task_in=task_in)
    except UserNotFound as exc:
        raise UserNotFoundError from exc
    except UserNotExistent as exc:
        raise UserNotExistentError from exc
    except ColumnNotFound as exc:
        raise ColumnNotFoundError from exc
    except SprintNotFound as exc:
        raise SprintNotFoundError from exc
    except BoardNotFound as exc:
        raise BoardNotFoundError from exc
    except GroupNotFound as exc:
        raise GroupNotFoundError from exc


@router_tasks.delete(
    '/{task_id}',
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_task(
    task_service: Annotated[TaskService, Depends()],
    task_id: Annotated[str, Path],
) -> None:
    await task_service.delete_task(task_id=UUID(task_id))


@router_tasks.patch('/{task_id}')
async def update_task(
    task_service: Annotated[TaskService, Depends()],
    task_id: Annotated[str, Path],
    task_update: TaskPartialUpdateRequest,
) -> TaskResponse:
    try:
        return await task_service.task_partial_update(
            task_id=UUID(task_id),
            task_update=task_update,
        )
    except TaskNotFound as exc:
        raise TaskNotFoundError from exc


@router_tasks.get('/')
async def get_tasks_by_filters(
    task_service: Annotated[TaskService, Depends()],
    author_id: list[UUID] | None = Query(None),  # noqa: B008
    assignee_id: list[UUID] | None = Query(None),  # noqa: B008
    status_filter: list[StatusEnum] | None = Query(None),  # noqa: B008
) -> TaskListResponse:
    try:
        return await task_service.get_tasks(
            author_id=author_id,
            assignee_id=assignee_id,
            status_filter=status_filter,
        )
    except TaskNotFound as exc:
        raise TaskNotFoundError from exc
