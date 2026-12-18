from fastapi import APIRouter
from homelake_catalog.api.v1.endpoints import (
    catalogs,
    schemas,
    storage_locations,
    tables,
    columns,
    table_properties
    )

api_router=APIRouter(prefix="/api/v1")
api_router.include_router(catalogs.router)
api_router.include_router(schemas.router)
api_router.include_router(tables.router)
api_router.include_router(storage_locations.router)
api_router.include_router(columns.router)
api_router.include_router(table_properties.router)