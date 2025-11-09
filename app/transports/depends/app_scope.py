from sqlalchemy.ext.asyncio import AsyncEngine

from app.utils.models import AppRequest


def postgres_engine_depend(request: AppRequest) -> AsyncEngine:
    return request.state.postgres_engine
