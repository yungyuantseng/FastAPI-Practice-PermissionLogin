from app.db.users import mock_data
from app.repository.user_repository import UserRepository
from fastapi import Depends
from app.service.user_service import UserService

from app.repository.product_repository import ProductRepository
from app.service.product_service import ProductService
from app.db.products import mock_product_data

def get_user_repository():
    return UserRepository(mock_data)

def get_user_service(repository: UserRepository=Depends(get_user_repository)):
    return UserService(repository)

def get_product_repository():
    return ProductRepository(mock_product_data)

def get_product_service(repository: ProductRepository=Depends(get_product_repository)):
    return ProductService(repository)