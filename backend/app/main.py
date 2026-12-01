import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.health import router as health_router
from app.api.agent import router as agent_router
from app.api.reports import router as reports_router
from app.api.approvals import router as approvals_router
from app.api.email_records import router as email_records_router
from app.api.execution_history import router as execution_history_router
from app.api.integration_settings import router as integration_settings_router
from app.api.leads import router as leads_router
from app.api.meetings import router as meetings_router
from app.api.tasks import router as tasks_router
from app.api.users import router as users_router
from app.config import get_settings
from app.database.session import create_database
from fastapi import Request
from fastapi.responses import JSONResponse
from app.services.errors import IntegrationDisabledError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)
logger = logging.getLogger(__name__)

settings = get_settings()


@asynccontextmanager
async def lifespan(application: FastAPI):
    logger.info("Starting %s", settings.app_name)
    create_database()
    yield
    logger.info("Stopping %s", settings.app_name)


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(agent_router)
app.include_router(users_router)
app.include_router(leads_router)
app.include_router(tasks_router)
app.include_router(email_records_router)
app.include_router(approvals_router)
app.include_router(meetings_router)
app.include_router(execution_history_router)
app.include_router(integration_settings_router)
app.include_router(reports_router)


@app.exception_handler(IntegrationDisabledError)
async def integration_disabled_handler(request: Request, exc: IntegrationDisabledError):
    return JSONResponse(
        status_code=503,
        content={"detail": str(exc), "source": "mock_guard"},
    )

