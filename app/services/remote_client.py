import os
import httpx

REMOTE_SERVER = os.getenv("REMOTE_SERVER", "http://127.0.0.1:9000")

async def remote_get(path: str):
    async with httpx.AsyncClient(timeout=15.0) as client:
        r = await client.get(f"{REMOTE_SERVER}/{path.lstrip('/')}")
        r.raise_for_status()
        try:
            return r.json()
        except Exception:
            return {"text": r.text}