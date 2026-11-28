from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path
from datetime import datetime, timezone
from .routes import auth_routes, service_router

app = FastAPI(title="Servicio de Envío de Correos", version="1.0")


app.include_router(auth_routes.router, prefix="/auth", tags=["auth"])

app.include_router(service_router.router, prefix="/service", tags=["service"])


BASE_DIR = Path(__file__).resolve().parent


@app.get("/", include_in_schema=False)
async def root():
    return FileResponse(
        BASE_DIR / "templates" / "index.html",
        media_type="text/html"
    )
@app.get("/status", tags=["System"])
async def status():
    return {
        "status": "online",
        "service": "MailService",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.head("/salud")
def salud():
    return {"status": "success", "message": "OK"}



