from fastapi import FastAPI

# importa il router remoto
from app.routes.remote import router as remote_router

app = FastAPI(title="Allertemo Backend")

@app.get("/health")
def health():
    return {"status": "ok"}

# collega il router
app.include_router(remote_router)