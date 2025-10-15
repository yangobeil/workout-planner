import os
from datetime import datetime

from dotenv import load_dotenv
from langchain.tools import tool
from langchain.agents import initialize_agent, AgentType
from langchain_openai import ChatOpenAI

from tools.google_calendar import get_personal_activities, get_run_activities
from tools.weather import get_weather_forecast


load_dotenv()

# Define tools using langchain's @tool decorator
@tool
def get_personal_activities_tool(date: str):
    """Retrieve personal activities for a given date from the user's personal Google Calendar."""
    return get_personal_activities(date)

@tool
def get_run_activities_tool(date: str):
    """Fetch run activities for a given date from the user's run Google Calendar."""
    return get_run_activities(date)

@tool
def get_weather_forecast_tool(days: int = 3):
    """Fetches the weather forecast for Montreal, Canada over a specified number of days."""
    return get_weather_forecast(days)

TOOLS = [
    get_personal_activities_tool,
    get_run_activities_tool,
    get_weather_forecast_tool
]

def call_langchain_agent(prompt: str, model: str = "gpt-3.5-turbo", temperature: float = 0.7) -> str:
    """
    Calls the LangChain agent with a given prompt and returns the final response.
    """
    today = datetime.today().strftime('%B %d, %Y')
    llm = ChatOpenAI(model=model, temperature=temperature)
    agent = initialize_agent(
        TOOLS,
        llm,
        agent=AgentType.OPENAI_FUNCTIONS,
        verbose=True,
        agent_kwargs={"system_message": f"Today is {today}. You are a helpful assistant."}
    )
    return agent.invoke(prompt)
