
from homelake_catalog.core.logging import get_logger, configure_logging
from homelake_catalog.db.session import SessionLocal
from homelake_catalog.db.seed import seed_storage_location
configure_logging()
logger=get_logger(__name__)
def main()->None:
    logger.info("Starting HomeLake catalog Seed.")
    with  SessionLocal() as session:
        try:
            seed_storage_location(session)
        except Exception:
            session.rollback()
            logger.exception("HomeLake Catalog seed failed.")
            raise
    logger.info('HomeLake catalog seed completed.')
if __name__ =="__main__":
    main()
