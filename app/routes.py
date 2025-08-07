from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def root():
    return {"message": "API funcionando com sucesso no Render!"}
