from typing import Tuple
from urllib.parse import urlencode
from app.config import settings
from google_auth_oauthlib.flow import Flow


def build_google_oauth_url(state: str = None) -> str:
    flow = Flow.from_client_config(
    {
    "web": {
    "client_id": settings.google_client_id,
    "client_secret": settings.google_client_secret,
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    }
    },
    scopes=["https://www.googleapis.com/auth/calendar"],
    redirect_uri=settings.google_oauth_redirect_uri,
    )
    auth_url, _ = flow.authorization_url(access_type='offline', include_granted_scopes='true')
    return auth_url


def exchange_code_for_credentials(code: str):
    flow = Flow.from_client_config(
    {
    "web": {
    "client_id": settings.google_client_id,
    "client_secret": settings.google_client_secret,
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    }
    },
    scopes=["https://www.googleapis.com/auth/calendar"],
    redirect_uri=settings.google_oauth_redirect_uri,
    )
    flow.fetch_token(code=code)
    return flow.credentials