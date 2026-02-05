from fastapi import Header, HTTPException
from app.config import API_KEY


def verify_api_key(x_api_key: str = Header(None)):
    """
    Verifies API key sent in request headers.
    Expected header:
        X-API-KEY: <your_api_key>
    """
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API Key"
        )
    return True
