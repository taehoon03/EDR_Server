from fastapi import APIRouter
router = APIRouter(prefix="/api/v1/rules", tags=["rules"])
@router.get("")
def list_rules():
    return []
