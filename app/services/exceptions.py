from app.services.base_exception import BaseExceptionService


class BoardNameAlreadyExists(BaseExceptionService):
    pass


class BoardNotFound(BaseExceptionService):
    pass


class BoardNotExistent(BaseExceptionService):
    pass


class ColumnNotFound(BaseExceptionService):
    pass


class GroupNameAlreadyExists(BaseExceptionService):
    pass


class GroupNotFound(BaseExceptionService):
    pass


class SprintNotFound(BaseExceptionService):
    pass


class UserEmailAlreadyExists(BaseExceptionService):
    pass


class UserNotFound(BaseExceptionService):
    pass


class UserNotExistent(BaseExceptionService):
    pass


class TaskNotFound(BaseExceptionService):
    pass
