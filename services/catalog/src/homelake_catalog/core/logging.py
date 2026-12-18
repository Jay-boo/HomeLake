import logging
from homelake_catalog.core.config import get_settings

def configure_logging()->None:
    settings=get_settings()
    logging.basicConfig(
        level=logging.DEBUG if settings.debug else logging.INFO,
        format= (
            "%(asctime)s | %(levelname)-8s | "
            "%(name)s | %(message)s"
        ),
        datefmt= "%Y-%m-%d %H:%M:%S"
    )

def get_logger(name:str)->logging.Logger:
    return logging.getLogger(name)
