class CatalogAlreadyExistsError(Exception):
    """Raised when a catalog name already exists."""
    pass


class SchemaAlreadyExistsError(Exception):
    """Raised when a schema name already exist"""
    pass


class CatalogNotFoundError(Exception):
    """Raised when a catalog is not found"""
    pass


class TableAlreadyExistsError(Exception):
    """Raised when a table name already exist"""
    pass

class SchemaNotFoundError(Exception):
    """Raised when a schema is not found"""
    pass


class StorageLocationNotFoundError(Exception):
    """Raises when a storage localtion is not found"""


class TableNotFoundError(Exception):
    """Raises when a Table  is not found"""
    pass