from fastapi import FastAPI
from contextlib import asynccontextmanager
from homelake_catalog.core.logging import configure_logging,get_logger
from homelake_catalog.db.session import SessionLocal
from homelake_catalog.db.seed import seed_storage_location

from homelake_catalog.api.v1.router import api_router
configure_logging()
logger=get_logger(__name__)


@asynccontextmanager
async def lifespan(app:FastAPI):
    logger.info("Starting HomeLake Catalog ...")
    with SessionLocal() as session:
        try:
            seed_storage_location(session)
        except Exception:
            session.rollback()
            logger.exception("HomeLake Catalog initialiazation failed.")
            raise
    logger.info("HomeLake Catalog initialized")
    yield
    logger.info("Shutting down HomeLake Catalog ...")
    



app = FastAPI(
    title="HomeLake catalog",
    description="Metadata catalog and sstorage management for homelake",
    version="0.1.0",
    lifespan=lifespan
)
app.include_router(api_router)


@app.get("/health")
def health_check():
    return {
        "status":"healthy",
        "service":"homelake-catalog"
    }