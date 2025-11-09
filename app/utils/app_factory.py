from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI

from app.integrations.postgres.providers import postgres_engine_provide
from app.transports.handlers.boards.handler import router_boards
from app.transports.handlers.clolumns.handler import router_columns
from app.transports.handlers.groups.handler import router_groups
from app.transports.handlers.sprints.handler import router_sprints
from app.transports.handlers.tasks.handler import router_tasks
from app.transports.handlers.users.handler import router_users
from app.utils.config import AppSettings, get_app_settings, get_env_settings


class AppFactory:
    @classmethod
    def make(
        cls,
        app_settings: AppSettings,
    ) -> FastAPI:
        app = FastAPI(
            debug=app_settings.debug,
            version=app_settings.version,
            title=app_settings.app_name,
            lifespan=cls.lifespan,
        )

        cls.include_routers(app)
        return app

    @classmethod
    def include_routers(
        cls,
        app: FastAPI,
    ) -> None:
        app.include_router(router_boards)
        app.include_router(router_columns)
        app.include_router(router_groups)
        app.include_router(router_sprints)
        app.include_router(router_users)
        app.include_router(router_tasks)

    @classmethod
    @asynccontextmanager
    async def lifespan(
        cls,
        app: FastAPI,  # noqa: ARG003
    ) -> AsyncGenerator[dict[str, Any]]:
        env_settings = get_env_settings()
        async with postgres_engine_provide(env_settings.postgres_dsn.get_secret_value()) as engine:
            yield {
                'app_settings': get_app_settings(),
                'env_settings': env_settings,
                'postgres_engine': engine,
            }
