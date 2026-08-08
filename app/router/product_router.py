from fastapi import APIRouter, Depends
from app.dependencies import get_product_service
from app.service.product_service import ProductService
from fastapi import HTTPException, status

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/{prod_id}")
def get_prod_by_id(prod_id: str, service: ProductService=Depends(get_product_service)):
    result = service.get_product_service_by_id(prod_id)
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="product not found"
        )
    return result
    