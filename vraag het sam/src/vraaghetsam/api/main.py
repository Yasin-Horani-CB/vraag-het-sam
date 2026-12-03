"""FastAPI application. Start it with `uvicorn vraaghetsam.api.main:app`."""

from importlib.metadata import version

from fastapi import FastAPI

from vraaghetsam.api.routes_health import router as health_router


def create_app() -> FastAPI:
    """Build the app. Creating it never touches the database: adapters connect on first use."""
    app = FastAPI(title="Vraag het Sam API", version=version("vraaghetsam"))
    app.include_router(health_router)
    return app


app = create_app()
