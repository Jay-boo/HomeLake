from sqlalchemy import text

from homelake_catalog.db.session import engine


def test_database_connection():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        assert result.scalar_one() == 1

test_database_connection()