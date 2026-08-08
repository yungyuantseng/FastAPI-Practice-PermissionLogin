from app.repository.product_repository import ProductRepository


class ProductService:
    def __init__(self, repository: ProductRepository):
        self.repo = repository

    def get_product_service_by_id(self, prod_id):
        return self.repo.get_product_by_id(prod_id)