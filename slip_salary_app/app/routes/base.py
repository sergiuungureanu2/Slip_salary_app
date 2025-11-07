from fastapi import APIRouter

router = APIRouter()

@router.get("/Health")
def health_check():
    return {"status": "API up and running"}
