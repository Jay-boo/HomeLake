import pytest
from sqlalchemy import create_engine, text
from testcontainers.postgres import PostgresContainer
from homelake_catalog.db.base import Base

@pytest.fixture(scope='function')
def test_engine():
    with PostgresContainer(
        "postgres:16",
        username='homelake-test',
        password='homelake-test',
        dbname='hommelake_test',
        driver="psycopg"
    ) as postgres:
        psql_url=postgres.get_connection_url()
        engine=create_engine(url=psql_url)
        with engine.begin() as connection:
            connection.execute(
                text("CREATE SCHEMA homelake_catalog")
            )

        Base.metadata.create_all(engine)
        yield engine
        engine.dispose()
