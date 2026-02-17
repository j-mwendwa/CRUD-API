"""Tests for item endpoints."""
from fastapi.testclient import TestClient


def test_create_item(client: TestClient):
    """Test creating an item."""
    response = client.post(
        "/items",
        json={"title": "Test Item", "description": "A test item"},
    )
    assert response.status_code == 201
    assert response.json()["title"] == "Test Item"
    assert response.json()["description"] == "A test item"
    assert "id" in response.json()


def test_read_items(client: TestClient):
    """Test reading items."""
    # Create some items
    client.post("/items", json={"title": "Item 1", "description": "First item"})
    client.post("/items", json={"title": "Item 2", "description": "Second item"})
    
    response = client.get("/items")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_read_item(client: TestClient):
    """Test reading a single item."""
    # Create an item
    create_response = client.post(
        "/items",
        json={"title": "Test Item", "description": "A test item"},
    )
    item_id = create_response.json()["id"]
    
    # Read the item
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["id"] == item_id
    assert response.json()["title"] == "Test Item"


def test_read_nonexistent_item(client: TestClient):
    """Test reading a nonexistent item."""
    response = client.get("/items/999")
    assert response.status_code == 404


def test_update_item(client: TestClient):
    """Test updating an item."""
    # Create an item
    create_response = client.post(
        "/items",
        json={"title": "Original Title", "description": "Original description"},
    )
    item_id = create_response.json()["id"]
    
    # Update the item
    update_response = client.put(
        f"/items/{item_id}",
        json={"title": "Updated Title"},
    )
    assert update_response.status_code == 200
    assert update_response.json()["title"] == "Updated Title"
    assert update_response.json()["description"] == "Original description"


def test_delete_item(client: TestClient):
    """Test deleting an item."""
    # Create an item
    create_response = client.post(
        "/items",
        json={"title": "Test Item", "description": "A test item"},
    )
    item_id = create_response.json()["id"]
    
    # Delete the item
    delete_response = client.delete(f"/items/{item_id}")
    assert delete_response.status_code == 204
    
    # Verify it's deleted
    get_response = client.get(f"/items/{item_id}")
    assert get_response.status_code == 404


def test_health_check(client: TestClient):
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root_endpoint(client: TestClient):
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()
