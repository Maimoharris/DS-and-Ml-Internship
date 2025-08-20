from langchain.chat_models import init_chat_model
from langchain.agents import initialize_agent,AgentType,Tool
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from langchain.tools import Tool
import os

gemini_api_key = os.getenv("GEMINI_API_KEY")

model=init_chat_model(model="gemini-2.5-flash",model_provider="google_genai",api_key=gemini_api_key)


def authorizeCallenderAccess():
    # Function to authorize calendar access
    flow=InstalledAppFlow.from_client_secrets_file('credentials.json', ['https://www.googleapis.com/auth/calendar'])
    credentials = flow.run_local_server(port=0)
    return build('calendar', 'v3', credentials=credentials)

def fetchCalenderEvents():
    # Function to fetch calendar events
    pass
def createCalenderEvent(event_name,start_time,end_time):
        # Function to create a calendar event
    service= authorizeCallenderAccess()
    event={
        'summary': event_name,
        'start': {
            'dateTime': start_time,
            'timeZone': 'Africa/Douala',
        },
        'end': {
            'dateTime': end_time,
            'timeZone': 'Africa/Douala',
        },
    }
    created_event = service.events().insert(calendarId='primary', body=event).execute()
    return f"Event created: {created_event.get('htmlLink')}"




tools = [
    Tool(
        name="Create Google Calendar Event",
        func=lambda q: createCalenderEvent("Meeting", "2025-08-13T10:00:00Z", "2025-08-13T11:00:00Z"),
        description="Schedules a meeting in Google Calendar."
    )
]

agent=initialize_agent(
    tools=tools,
    llm=model,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

agent.invoke("Schedule me a meeting with Tasha maxwell on 19/08/2025 it will last for 1 hour")