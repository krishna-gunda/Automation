from fastapi import Header, HTTPException, status

from app.config import get_settings


def require_n8n_integration_token(
    x_integration_token: str | None = Header(default=None),
) -> None:
    settings = get_settings()
    if not settings.n8n_webhook_token:
        return
    if x_integration_token != settings.n8n_webhook_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing or invalid n8n integration token",
        )
