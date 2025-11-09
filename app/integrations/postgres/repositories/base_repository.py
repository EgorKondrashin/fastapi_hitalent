from typing import Annotated

from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.transports.depends.postgres import session_depend


class BaseRepository:
    def __init__(self, session: Annotated[AsyncSession, Depends(session_depend)]) -> None:
        self._session = session
