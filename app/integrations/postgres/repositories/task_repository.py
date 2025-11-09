from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import IntegrityError, MultipleResultsFound, NoResultFound

from app.integrations.postgres.dtos.task_dto import (
    TaskCreateDTO,
    TaskListResponseDTO,
    TaskPartialUpdateDTO,
    TaskResponseDTO,
)
from app.integrations.postgres.exceptions import (
    BoardNotFoundPostgres,
    ColumnNotFoundPostgres,
    GroupNotFoundPostgres,
    SprintNotFoundPostgres,
    TaskNotFoundPostgres,
    UserNotExistentPostgres,
    UserNotFoundPostgres,
)
from app.integrations.postgres.models.task import TaskModel
from app.integrations.postgres.repositories.base_repository import BaseRepository
from app.transports.handlers.tasks.models import StatusEnum
from app.utils.integrations.postgres.base_exception import sqlalchemy_error_handle


class TaskRepository(BaseRepository):
    @sqlalchemy_error_handle
    async def add_one(
        self,
        task_in: TaskCreateDTO,
    ) -> TaskResponseDTO:
        task = TaskModel(**task_in.model_dump())
        self._session.add(task)
        try:
            await self._session.flush()
            await self._session.refresh(task)
        except IntegrityError as exc:
            await self._session.rollback()
            if 'tasks_author_id_fkey' in exc.args[0]:
                raise UserNotFoundPostgres from exc
            if 'tasks_assignee_id_fkey' in exc.args[0]:
                raise UserNotExistentPostgres from exc
            if 'tasks_column_id_fkey' in exc.args[0]:
                raise ColumnNotFoundPostgres from exc
            if 'tasks_sprint_id_fkey' in exc.args[0]:
                raise SprintNotFoundPostgres from exc
            if 'tasks_board_id_fkey' in exc.args[0]:
                raise BoardNotFoundPostgres from exc
            if 'tasks_group_id_fkey' in exc.args[0]:
                raise GroupNotFoundPostgres from exc
        return TaskResponseDTO.model_validate(task, from_attributes=True)

    @sqlalchemy_error_handle
    async def get_one(
        self,
        task_id: UUID,
    ) -> TaskResponseDTO:
        stmt = select(TaskModel).where(TaskModel.id == task_id)
        task = await self._session.scalar(stmt)
        if task is None:
            raise TaskNotFoundPostgres
        return TaskResponseDTO.model_validate(task, from_attributes=True)

    @sqlalchemy_error_handle
    async def delete_task(
        self,
        task_id: UUID,
    ) -> None:
        stmt = delete(TaskModel).where(TaskModel.id == task_id)
        await self._session.execute(stmt)
        await self._session.flush()

    @sqlalchemy_error_handle
    async def update_task(
        self,
        task_id: UUID,
        task_update: TaskPartialUpdateDTO,
    ) -> TaskResponseDTO:
        stmt = (
            update(TaskModel)
            .where(TaskModel.id == task_id)
            .values(**task_update.model_dump(exclude_none=True))
            .returning(TaskModel)
        )
        result = await self._session.execute(stmt)
        try:
            updated_task = result.scalar_one()
        except (NoResultFound, MultipleResultsFound) as exc:
            raise TaskNotFoundPostgres from exc
        await self._session.flush()
        return TaskResponseDTO.model_validate(updated_task, from_attributes=True)

    @sqlalchemy_error_handle
    async def get_tasks_by_filter_all(
        self,
        author_id: list[UUID] | None,
        assignee_id: list[UUID] | None,
        status_filter: list[StatusEnum] | None,
    ) -> TaskListResponseDTO:
        stmt = select(TaskModel)

        if author_id:
            stmt = stmt.where(TaskModel.author_id.in_(author_id))

        if status_filter:
            stmt = stmt.where(TaskModel.status.in_(status_filter))

        if assignee_id:
            stmt = stmt.where(TaskModel.assignee_id.in_(assignee_id))

        result = await self._session.execute(stmt)
        try:
            tasks = result.scalars().all()
        except (NoResultFound, MultipleResultsFound) as exc:
            raise TaskNotFoundPostgres from exc
        return TaskListResponseDTO(
            tasks=[TaskResponseDTO.model_validate(task, from_attributes=True) for task in tasks],
        )
