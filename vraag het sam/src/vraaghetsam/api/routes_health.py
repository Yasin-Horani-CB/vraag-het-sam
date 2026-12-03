"""GET /health: is the API up, and does its database answer?"""

import logging
from typing import Annotated, Literal

from fastapi import APIRouter, Depends, Response, status
from pydantic import BaseModel

from vraaghetsam.api.dependencies import get_database_probe
from vraaghetsam.ports.protocols import DatabaseProbe

logger = logging.getLogger(__name__)

router = APIRouter(tags=["health"])

Status = Literal["ok", "unavailable"]


class HealthResponse(BaseModel):
    status: Status
    database: Status


@router.get(
    "/health",
    response_model=HealthResponse,
    responses={status.HTTP_503_SERVICE_UNAVAILABLE: {"model": HealthResponse}},
)
def health(
    response: Response,
    probe: Annotated[DatabaseProbe, Depends(get_database_probe)],
) -> HealthResponse:
    try:
        database_available = probe.is_available()
    except Exception as error:
        # A probe should not raise; if it does, report "unavailable" without any details.
        logger.warning("Database probe raised: %s", type(error).__name__)
        database_available = False

    if database_available:
        return HealthResponse(status="ok", database="ok")

    response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return HealthResponse(status="unavailable", database="unavailable")
