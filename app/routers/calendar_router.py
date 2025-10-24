from fastapi import APIRouter, HTTPException
from fastapi.responses import RedirectResponse
from google.oauth2.credentials import Credentials
from app.utils.oauth import build_google_oauth_url, exchange_code_for_credentials
from app.services.google_calendar import GoogleCalendarService
from app.agents.calendar_agent import CalendarAgent
from app.schemas import PromptRequest, AgentResponse
from app.services.ollama_client import ollama

router = APIRouter(prefix="/calendar", tags=["calendar"])

# Start Google OAuth
@router.get("/auth")
async def auth_start():
    return RedirectResponse(build_google_oauth_url())

# OAuth callback
@router.get("/auth/callback")
async def auth_callback(code: str):
    try:
        creds = exchange_code_for_credentials(code)
        return {
            "access_token": creds.token,
            "refresh_token": creds.refresh_token,
            "scopes": creds.scopes
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"OAuth failed: {str(e)}")

# Agent-assisted event creation
@router.post("/agent/create", response_model=AgentResponse)
async def agent_create_event(req: PromptRequest):
    try:
        creds = Credentials(token=req.access_token)
        service = GoogleCalendarService(creds)
        agent = CalendarAgent(ollama)
        result = await agent.plan_event(service, req.prompt)
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
