from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import pytest
from app.main import app
from app.database import Base, get_db

# Setup in-memory SQLite for testing
SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    # Create admin user for auth
    from app.crud import create_user
    from app.schemas import UserInDB
    from app.auth import get_password_hash
    db = TestingSessionLocal()
    hashed_password = get_password_hash("admin")
    create_user(db, UserInDB(username="admin", hashed_password=hashed_password))
    db.close()
    yield
    Base.metadata.drop_all(bind=engine)

def get_auth_token():
    response = client.post(
        "/token",
        data={"username": "admin", "password": "admin"}
    )
    return response.json()["access_token"]

def test_create_employee():
    token = get_auth_token()
    response = client.post(
        "/api/employees/",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "Alice", "email": "alice@example.com", "department": "HR", "role": "Manager"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Alice"
    assert data["email"] == "alice@example.com"
    assert "id" in data

def test_create_employee_duplicate_email():
    token = get_auth_token()
    # Create first
    client.post(
        "/api/employees/",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "Alice", "email": "alice@example.com"}
    )
    # Create duplicate
    response = client.post(
        "/api/employees/",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "Bob", "email": "alice@example.com"}
    )
    assert response.status_code == 400
    assert response.json()["detail"] == "Email already registered"

def test_read_employees():
    token = get_auth_token()
    client.post(
        "/api/employees/",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "Alice", "email": "alice@example.com"}
    )
    client.post(
        "/api/employees/",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "Bob", "email": "bob@example.com"}
    )
    response = client.get("/api/employees/", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert len(response.json()) == 2

def test_read_employee_by_id():
    token = get_auth_token()
    create_response = client.post(
        "/api/employees/",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "Alice", "email": "alice@example.com"}
    )
    emp_id = create_response.json()["id"]
    
    response = client.get(f"/api/employees/{emp_id}/", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["name"] == "Alice"

def test_read_employee_not_found():
    token = get_auth_token()
    response = client.get("/api/employees/999/", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 404

def test_delete_employee():
    token = get_auth_token()
    create_response = client.post(
        "/api/employees/",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "Alice", "email": "alice@example.com"}
    )
    emp_id = create_response.json()["id"]
    
    response = client.delete(f"/api/employees/{emp_id}/", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 204
    
    # Verify deletion
    get_response = client.get(f"/api/employees/{emp_id}/", headers={"Authorization": f"Bearer {token}"})
    assert get_response.status_code == 404
