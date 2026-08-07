from app.db.users import mock_data
from app.repository.user_repository import UserRepository
from fastapi import Depends
from app.service.user_service import UserService

def get_user_repository():
    return UserRepository(mock_data)

def get_user_service(repository: UserRepository=Depends(get_user_repository)):
    return UserService(repository)