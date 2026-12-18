from sqlalchemy.orm import Session
from sqlalchemy import select
from homelake_catalog.models import StorageLocation
from homelake_catalog.core.logging import get_logger

logger=get_logger(__name__)


def seed_storage_location(session:Session)->None:
    existing_location=session.scalar(
        select(StorageLocation).where(
            StorageLocation.name=="homelake_default"
        )
    )
    if existing_location:
        logger.info("Default storage location already exists. Skipping")
        return 

    storage_location=StorageLocation(
        name="homelake_default",
        provider="MINIO",
        endpoint="http://minio:9000",
        bucket="homelake-warehouse",
        base_path="warehouse/",
        is_default=True
    )
    session.add(storage_location)
    session.commit()
    logger.info("Default storage location created.")
