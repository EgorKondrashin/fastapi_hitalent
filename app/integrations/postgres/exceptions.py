from app.integrations.postgres.base_exception import BasePostgresError


class BoardNotFoundPostgres(BasePostgresError):
    pass


class BoardNameAlreadyExistsPostgres(BasePostgresError):
    pass


class BoardNotExistentPostgres(BasePostgresError):
    pass


class ColumnNotFoundPostgres(BasePostgresError):
    pass


class GroupNameAlreadyExistsPostgres(BasePostgresError):
    pass


class GroupNotFoundPostgres(BasePostgresError):
    pass


class SprintNotFoundPostgres(BasePostgresError):
    pass


class TaskNotFoundPostgres(BasePostgresError):
    pass


class UserEmailAlreadyExistsPostgres(BasePostgresError):
    pass


class UserNotFoundPostgres(BasePostgresError):
    pass


class UserNotExistentPostgres(BasePostgresError):
    pass
