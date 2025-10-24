from app.services.ollama_client import OllamaClient, ollama
from app.services.google_calendar import GoogleCalendarService
from typing import Dict, Any
import json
import re

class CalendarAgent:
    def __init__(self, ollama_client: OllamaClient = None):
        # Use provided client or default singleton
        self.ollama = ollama_client or ollama

    async def plan_event(self, user_calendar_service: GoogleCalendarService, user_input: str) -> Dict[str, Any]:
        """
        Translate user prompt into a Google Calendar event using Ollama,
        then create the event in the user's calendar.
        """
        prompt = (
            "You are an assistant that translates user intent into a Google Calendar event JSON.\n"
            "Return valid JSON for the event body and then a short rationale.\n"
            "User request: " + user_input + "\n"
            "Respond with a JSON object only, with keys: 'event' and 'rationale'. The 'event' must be a valid Google Calendar event body.\n"
        )

        generated_text = await self.ollama.generate(prompt, max_tokens=512, temperature=0.1)

        # Extract JSON from generated text
        m = re.search(r"\{[\s\S]*\}\s*", generated_text)
        if not m:
            return {"error": "model did not return JSON", "raw": generated_text}

        try:
            parsed = json.loads(m.group(0))
        except Exception as e:
            return {"error": "json parse error", "raw": generated_text, "exception": str(e)}

        event = parsed.get("event")
        rationale = parsed.get("rationale")

        if not event:
            return {"error": "No event returned by model", "raw": generated_text}

        created_event = user_calendar_service.create_event(event_body=event)

        return {"created_event": created_event, "rationale": rationale}

