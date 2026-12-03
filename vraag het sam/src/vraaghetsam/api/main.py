"""FastAPI application. Start it with `uvicorn vraaghetsam.api.main:app`."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from importlib.metadata import version

from fastapi import FastAPI

from vraaghetsam.api.dependencies import get_engine, release_engine
from vraaghetsam.api.routes_health import router as health_router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    # Fail fast: a missing or malformed DATABASE_URL stops the app here, with a clear error.
    # Building the engine does not connect, so a database that is down does not block startup.
    get_engine()
    yield
    release_engine()


def create_app() -> FastAPI:
    """Build the app. Building it reads no settings; starting it (lifespan) does."""
    app = FastAPI(title="Vraag het Sam API", version=version("vraaghetsam"), lifespan=lifespan)
    app.include_router(health_router)
    return app


app = create_app()
