from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from app.api.routes.auth import router as auth_router
from app.api.routes.requests import router as requests_router
from app.core.config import get_settings
from app.core.exceptions import invalid_credentials, unauthorized

settings = get_settings()
app = FastAPI(title=settings.app_name)

app.include_router(auth_router, prefix=settings.api_prefix)
app.include_router(requests_router, prefix=settings.api_prefix)


@app.get("/api/v1/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/api/v1/health/ready")
def ready() -> dict:
    return {"status": "ready"}


@app.exception_handler(HTTPException)
def http_exception_handler(_: Request, exc: HTTPException) -> JSONResponse:
    payload = exc.detail if isinstance(exc.detail, dict) else {"message": str(exc.detail)}
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": payload},
        headers=getattr(exc, "headers", None),
    )


@app.exception_handler(Exception)
def generic_exception_handler(_: Request, __: Exception) -> JSONResponse:
    return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})


@app.exception_handler(type(invalid_credentials()))
def invalid_credentials_handler(_, exc):
    return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})


@app.exception_handler(type(unauthorized()))
def unauthorized_handler(_, exc):
    return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})
