from datetime import datetime, timedelta
from typing import List, Dict, Any

from googleapiclient.discovery import build
from google.oauth2.service_account import Credentials


# Set the path to your service account JSON file here
SERVICE_ACCOUNT_FILE: str = 'my-project-gmap-252012-287dc58895ec.json'


def get_activities_for_day(
    calendar_id: str,
    date: str
) -> List[Dict[str, Any]]:
    """
    Fetches events from Google Calendar for a specific day.

    Args:
        calendar_id (str): The Google Calendar ID.
        date (str): Date in 'YYYY-MM-DD' format.

    Returns:
        list: List of events for the given day.
    """
    # Authenticate using service account
    creds: Credentials = Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=['https://www.googleapis.com/auth/calendar.readonly']
    )
    service = build('calendar', 'v3', credentials=creds)

    # Define time range for the day
    start_datetime: datetime = datetime.strptime(date, "%Y-%m-%d")
    end_datetime: datetime = start_datetime + timedelta(days=1)
    time_min: str = start_datetime.isoformat() + 'Z'
    time_max: str = end_datetime.isoformat() + 'Z'

    # Fetch events
    events_result: Dict[str, Any] = service.events().list(
        calendarId=calendar_id,
        timeMin=time_min,
        timeMax=time_max,
        singleEvents=True,
        orderBy='startTime'
    ).execute()
    events: List[Dict[str, Any]] = events_result.get('items', [])
    return events


def get_personal_activities(date: str) -> List[Dict[str, Any]]:
    """
    Retrieve and extract personal activities for a given date from a specific Google Calendar.

    Args:
        date (str): The date for which to retrieve activities, in 'YYYY-MM-DD' format.

    Returns:
        list[dict[str, object]]: A list of dictionaries, each containing the 'summary', 'start', and 'end'
        fields for an event on the specified date.
    """
    activities = get_activities_for_day("ninigobeil@gmail.com", date)
    extracted = []
    for event in activities:
        extracted.append({
            "summary": event.get("summary"),
            "start": event.get("start", {}).get("dateTime"),
            "end": event.get("end", {}).get("dateTime"),
        })
    return extracted


def get_run_activities(date: str) -> List[Dict[str, Any]]:
    """
    Fetches and extracts run activities from a specific Google Calendar for a given date.

    Args:
        date (str): The date for which to retrieve run activities, formatted as 'YYYY-MM-DD'.

    Returns:
        List[Dict[str, Any]]: A list of dictionaries, each containing the 'summary', 'start', and 'end' datetime of a run activity event.
    """
    activities = get_activities_for_day("5fc0a803832a36812d4e6c3c1efe340efea37a37c6a0db14b8eef5840b6b862c@group.calendar.google.com", date)
    extracted = []
    for event in activities:
        extracted.append({
            "summary": event.get("summary"),
            "start": event.get("start", {}).get("dateTime"),
            "end": event.get("end", {}).get("dateTime"),
        })
    return extracted
