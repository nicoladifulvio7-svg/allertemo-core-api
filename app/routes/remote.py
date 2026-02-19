from fastapi import APIRouter, HTTPException
from app.services.remote_client import remote_get

router = APIRouter(prefix="/remote", tags=["Remote"])

@router.get("/{path:path}")
async def proxy_get(path: str):
    try:
        return await remote_get(path)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Errore server remoto: {e}")