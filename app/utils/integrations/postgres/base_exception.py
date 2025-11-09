from collections.abc import Callable, Generator
from contextlib import contextmanager
from functools import wraps
from inspect import iscoroutinefunction
from typing import cast

from sqlalchemy.exc import SQLAlchemyError

from app.integrations.postgres.base_exception import BasePostgresError


@contextmanager
def sqlalchemy_error_manager() -> Generator[None]:
    try:
        yield
    except SQLAlchemyError as exc:
        raise BasePostgresError from exc


def sqlalchemy_error_handle[**P, R](func: Callable[P, R]) -> Callable[P, R]:
    if iscoroutinefunction(func):

        @wraps(func)
        async def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            with sqlalchemy_error_manager():
                return await func(*args, **kwargs)
    else:

        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            with sqlalchemy_error_manager():
                return func(*args, **kwargs)

    return cast('Callable[P, R]', wrapper)
