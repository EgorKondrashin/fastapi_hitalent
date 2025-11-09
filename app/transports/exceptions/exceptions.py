from starlette import status

from app.transports.exceptions.base_transport_exception import BaseTransportException


class BoardNotFoundError(BaseTransportException):
    detail = 'Доска с таким id не найдена.'
    status_code = status.HTTP_404_NOT_FOUND


class BoardNameAlreadyExistsError(BaseTransportException):
    detail = 'Доска с таким названием уже существует.'
    status_code = status.HTTP_422_UNPROCESSABLE_CONTENT


class ColumnNotFoundError(BaseTransportException):
    detail = 'Столбец с таким id не найден.'
    status_code = status.HTTP_404_NOT_FOUND


class BoardNotExistentError(BaseTransportException):
    detail = 'Доски с таким id не существует.'
    status_code = status.HTTP_422_UNPROCESSABLE_CONTENT


class GroupNotFoundError(BaseTransportException):
    detail = 'Группа с таким id не найдена.'
    status_code = status.HTTP_404_NOT_FOUND


class GroupNameAlreadyExistsError(BaseTransportException):
    detail = 'Группа с таким названием уже существует.'
    status_code = status.HTTP_422_UNPROCESSABLE_CONTENT


class SprintNotFoundError(BaseTransportException):
    detail = 'Спринт с таким id не найден.'
    status_code = status.HTTP_404_NOT_FOUND


class UserNotFoundError(BaseTransportException):
    detail = 'Пользователь с таким id не найден.'
    status_code = status.HTTP_404_NOT_FOUND


class UserNotExistentError(BaseTransportException):
    detail = 'Пользователя с таким id не существует.'
    status_code = status.HTTP_422_UNPROCESSABLE_CONTENT


class UserEmailAlreadyExistsError(BaseTransportException):
    detail = 'Пользователь с таким Email уже существует.'
    status_code = status.HTTP_422_UNPROCESSABLE_CONTENT


class TaskNotFoundError(BaseTransportException):
    detail = 'Задача с таким id не найдена.'
    status_code = status.HTTP_404_NOT_FOUND
