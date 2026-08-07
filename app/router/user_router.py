from fastapi import APIRouter, Depends
from app.dependencies import get_user_service
from app.service.user_service import UserService
from fastapi import HTTPException, status

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/{user_id}")
def get_user_by_id(user_id: int, service: UserService=Depends(get_user_service)):
    result = service.get_by_user_id(user_id)
    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="user not found"
        )
    
    return result