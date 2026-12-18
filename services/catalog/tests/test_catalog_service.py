import pytest
from homelake_catalog.models.schema import Schema
from homelake_catalog.services.catalog import (create_catalog,
                                               CatalogCreate,CatalogUpdate,
                                                 list_catalogs,
                                                 get_catalog,
                                                 update_catalog,delete_catalog)
from homelake_catalog.models.catalog import Catalog
from homelake_catalog.core.exceptions import CatalogAlreadyExistsError
from sqlalchemy.orm import Session

def test_create_catalog(test_engine):
    with Session(test_engine) as session:
        catalog=create_catalog(
            session=session,
            payload=CatalogCreate(
                    name="ecommerce_dev",
                    description="E-commerce development catalog"
                                  )
            )
        assert catalog.id is not None
        assert catalog.name == "ecommerce_dev"
        assert catalog.description=='E-commerce development catalog'

        persisted_catalog=session.get(Catalog,catalog.id)
        assert persisted_catalog is not None
        assert persisted_catalog.name =="ecommerce_dev"
        assert persisted_catalog.description=='E-commerce development catalog'


def test_list_catalogs(test_engine):
    with Session(test_engine) as session:
        create_catalog(
            session=session,
            payload=CatalogCreate(
                    name="ecommerce_dev",
                    description="E-commerce development catalog"
                                  )
            )
        create_catalog(
            session=session,
            payload=CatalogCreate(
                    name="ecommerce_prd",
                    description="E-commerce production catalog"
                                  )
            )
        catalogs=list_catalogs(session)
        assert len(catalogs)==2
        assert [catalog.name for catalog in catalogs]==['ecommerce_dev','ecommerce_prd']


def test_get_catalog(test_engine):
    with Session(test_engine) as session:

        catalog=create_catalog(
            session=session,
            payload=CatalogCreate(
                    name="ecommerce_dev",
                    description="E-commerce development catalog"
                                  )
            )
        founded_catalog=get_catalog(session,catalog_id=catalog.id)
        assert founded_catalog
        assert founded_catalog.id == catalog.id
        assert founded_catalog.name =="ecommerce_dev"
        assert founded_catalog.description=="E-commerce development catalog"


def test_update_catalog(test_engine):
    with Session(test_engine) as session:

        catalog=create_catalog(
            session=session,
            payload=CatalogCreate(
                    name="ecommerce_dev",
                    description="E-commerce development catalog"
                                  )
            )
        updated_catalog=update_catalog(
            session,
            catalog=catalog,
            payload=CatalogUpdate(
                name="ecommerce_dev_updated",
                description="description updated"
                )
            )
        assert  updated_catalog.id==catalog.id
        assert updated_catalog.name=="ecommerce_dev_updated"
        assert updated_catalog.description=="description updated"

def test_delete_catalog(test_engine): 
    with Session(test_engine) as session:

        catalog=create_catalog(
            session=session,
            payload=CatalogCreate(
                    name="ecommerce_dev",
                    description="E-commerce development catalog"
                                  )
        )
        catalog_id_tbd=catalog.id
        delete_catalog(session,catalog=catalog)
        deleted_catalog=session.get(Catalog,catalog_id_tbd)
        assert deleted_catalog is None




def test_delete_catalog_cascades_to_schemas(test_engine):
    with Session(test_engine) as session:
        catalog = create_catalog(
            session=session,
            payload=CatalogCreate(name="ecommerce_dev"),
        )
        schema = Schema(
            name="bronze",
            catalog_id=catalog.id,
        )
        session.add(schema)
        session.commit()
        catalog_id=catalog.id
        schema_id=schema.id
        delete_catalog(session,catalog)
        assert session.get(Catalog,catalog_id) is None
        assert session.get(Schema,schema_id) is None


def test_create_duplicate_catalog(test_engine):
    with Session(test_engine) as session:
        create_catalog(
            session=session,
            payload=CatalogCreate(
                    name="ecommerce_dev",
                    description="E-commerce development catalog"
                                  )
        )

        
        with pytest.raises(CatalogAlreadyExistsError):
            create_catalog(
                session=session,
                payload=CatalogCreate(
                        name="ecommerce_dev",
                        description="E-commerce development catalog"
                                    )
            )

        
        