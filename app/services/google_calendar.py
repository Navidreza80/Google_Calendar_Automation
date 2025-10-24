from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from typing import Optional


SCOPES = ["https://www.googleapis.com/auth/calendar"]


class GoogleCalendarService:
    def __init__(self, credentials: Credentials):
        self.creds = credentials
        self.service = build("calendar", "v3", credentials=self.creds, cache_discovery=False)


    def list_events(self, calendar_id: str = 'primary', max_results: int = 10):
        events_result = self.service.events().list(
            calendarId=calendar_id,
            maxResults=max_results,
            singleEvents=True,
            orderBy='startTime'
        ).execute()
        return events_result.get('items', [])


    def create_event(self, calendar_id: str = 'primary', event_body: dict = None):
        event = self.service.events().insert(calendarId=calendar_id, body=event_body).execute()
        return event


    def update_event(self, calendar_id: str, event_id: str, event_body: dict):
        event = self.service.events().patch(calendarId=calendar_id, eventId=event_id, body=event_body).execute()
        return event


    def delete_event(self, calendar_id: str, event_id: str):
        return self.service.events().delete(calendarId=calendar_id, eventId=event_id).execute()