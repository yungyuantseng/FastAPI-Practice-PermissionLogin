from fastapi.testclient import TestClient
from app.repository.user_repository import UserRepository
from app.main import app
from app.dependencies import get_user_repository

test_data = {
    1: "Test User"
}


def override_get_user_repository():
    return UserRepository(test_data)

client = TestClient(app)

def test_get_existing_user():
    app.dependency_overrides[get_user_repository] = override_get_user_repository