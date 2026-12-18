
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from homelake_catalog.main import app
from homelake_catalog.api.v1.endpoints.catalogs import get_db


@pytest.fixture
def client(test_engine):
    def override_get_db():
        with Session(test_engine) as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    test_client = TestClient(app)

    yield test_client
    app.dependency_overrides.clear()

def test_create_catalog_api(client):
    response = client.post(
        "/api/v1/catalogs",
        json={
            "name": "ecommerce_dev",
            "description": "Development catalog",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "ecommerce_dev"
    assert data["description"] == "Development catalog"
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data

@pytest.mark.parametrize(
        "name",
        ['','   ',"\t","\n"]
                         
                         )
def test_create_catalog_invalid_name_api(client,name:str):

    response = client.post(
        "/api/v1/catalogs",
        json={
            "name": "\n",
        },
    )
    assert response.status_code==422



def test_create_duplicate_catalog_api(client):
    payload = {
        "name": "ecommerce_dev",
        "description": "Development catalog",
    }

    first_response = client.post("/api/v1/catalogs", json=payload)
    second_response = client.post("/api/v1/catalogs", json=payload)

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_list_catalogs_api(client):
    client.post(
        "/api/v1/catalogs",
        json={"name": "ecommerce_dev"},
    )
    client.post(
        "/api/v1/catalogs",
        json={"name": "ecommerce_prod"},
    )

    response = client.get("/api/v1/catalogs")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2
    assert [catalog["name"] for catalog in data] == [
        "ecommerce_dev",
        "ecommerce_prod",
    ]


def test_get_catalog_api(client):
    create_response = client.post(
        "/api/v1/catalogs",
        json={
            "name": "ecommerce_dev",
            "description": "Development catalog",
        },
    )

    catalog_id = create_response.json()["id"]

    response = client.get(f"/api/v1/catalogs/{catalog_id}")

    assert response.status_code == 200
    assert response.json()["id"] == catalog_id
    assert response.json()["name"] == "ecommerce_dev"

@pytest.mark.parametrize(
    "catalog_id",
    ["invalid", "123", "not-a-uuid"],
)
def test_get_catalog_invalid_uuid_api(client, catalog_id):
    response = client.get(f"/api/v1/catalogs/{catalog_id}")

    assert response.status_code == 422

def test_get_unknown_catalog_api(client):
    response = client.get(
        "/api/v1/catalogs/00000000-0000-0000-0000-000000000001"
    )

    assert response.status_code == 404


def test_update_catalog_api(client):
    create_response = client.post(
        "/api/v1/catalogs",
        json={
            "name": "ecommerce_dev",
            "description": "Initial description",
        },
    )

    catalog_id = create_response.json()["id"]

    response = client.patch(
        f"/api/v1/catalogs/{catalog_id}",
        json={
            "name": "ecommerce_staging",
            "description": "Updated description",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == catalog_id
    assert data["name"] == "ecommerce_staging"
    assert data["description"] == "Updated description"


def test_update_unknown_catalog_api(client):
    response = client.patch(
        "/api/v1/catalogs/00000000-0000-0000-0000-000000000001",
        json={"name": "unknown"},
    )

    assert response.status_code == 404


def test_update_catalog_duplicate_name_api(client):
    first = client.post(
        "/api/v1/catalogs",
        json={"name": "ecommerce_dev"},
    )

    second = client.post(
        "/api/v1/catalogs",
        json={"name": "ecommerce_prod"},
    )

    first_id = first.json()["id"]

    response = client.patch(
        f"/api/v1/catalogs/{first_id}",
        json={"name": "ecommerce_prod"},
    )

    assert response.status_code == 409

    # Verify that the original name is preserved
    check = client.get(f"/api/v1/catalogs/{first_id}")

    assert check.status_code == 200
    assert check.json()["name"] == "ecommerce_dev"



@pytest.mark.parametrize(
        "name",
        ["","   ","\t","\n"]
)
def test_update_catalog_invalid_name_api(client,name):
    created = client.post(
        "/api/v1/catalogs",
        json={"name": "ecommerce_dev"},
    )
    catalog_id = created.json()["id"]

    response = client.patch(
        f"/api/v1/catalogs/{catalog_id}",
        json={"name": name},
    )

    assert response.status_code == 422

def test_delete_catalog_api(client):
    create_response = client.post(
        "/api/v1/catalogs",
        json={"name": "ecommerce_dev"},
    )

    catalog_id = create_response.json()["id"]

    delete_response = client.delete(
        f"/api/v1/catalogs/{catalog_id}"
    )

    assert delete_response.status_code == 204

    get_response = client.get(
        f"/api/v1/catalogs/{catalog_id}"
    )

    assert get_response.status_code == 404


def test_delete_unknown_catalog_api(client):
    response = client.delete(
        "/api/v1/catalogs/00000000-0000-0000-0000-000000000001"
    )

    assert response.status_code == 404

        
