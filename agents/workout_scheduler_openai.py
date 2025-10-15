import json
import os
from datetime import datetime

import openai
from dotenv import load_dotenv

from tools.google_calendar import get_personal_activities, get_run_activities
from tools.weather import get_weather_forecast


load_dotenv()

# read the openai api key from an environment variable
openai.api_key = os.getenv("OPENAI_API_KEY")

# Tool definitions for function calling
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_personal_activities",
            "description": "Retrieve personal activities for a given date from the user's personal Google Calendar.",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {"type": "string", "description": "Date in 'YYYY-MM-DD' format."}
                },
                "required": ["date"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_run_activities",
            "description": "Fetch run activities for a given date from the user's run Google Calendar.",
            "parameters": {
                "type": "object",
                "properties": {
                    "date": {"type": "string", "description": "Date in 'YYYY-MM-DD' format."}
                },
                "required": ["date"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather_forecast",
            "description": "Fetches the weather forecast for Montreal, Canada over a specified number of days.",
            "parameters": {
                "type": "object",
                "properties": {
                    "days": {
                        "type": "integer",
                        "description": "Number of days to forecast. Defaults to 3."
                    }
                },
                "required": []
            }
        }
    }
]


def handle_tool_calls(tool_calls):
    """
    Executes tool calls returned by the model and returns tool messages for the next model call.
    """
    tool_messages = []
    for tool_call in tool_calls:
        tool_name = tool_call.function.name
        tool_args = json.loads(tool_call.function.arguments)
        if tool_name == "get_personal_activities":
            result = get_personal_activities(**tool_args)
        elif tool_name == "get_run_activities":
            result = get_run_activities(**tool_args)
        elif tool_name == "get_weather_forecast":
            result = get_weather_forecast(**tool_args)
        else:
            result = f"Tool {tool_name} not implemented."
        tool_messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(result)
        })
    return tool_messages


def call_openai_api(prompt: str, model: str = "gpt-3.5-turbo", temperature: float = 0.7) -> str:
    """
    Calls the OpenAI Chat API with a given prompt, handles tool calls, and returns the final response.
    """
    today = datetime.today().strftime('%B %d, %Y')
    messages = [
        {"role": "system", "content": f"Today is {today}. You are a helpful assistant."},
        {"role": "user", "content": prompt}
    ]
    response = openai.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=150,
        tools=TOOLS
    )
    message = response.choices[0].message

    # If tool calls are present, resolve them and call the model again with the results
    if hasattr(message, "tool_calls") and message.tool_calls:
        tool_messages = handle_tool_calls(message.tool_calls)
        messages.append(message)  # Add the assistant's tool call message
        messages.extend(tool_messages)
        followup_response = openai.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=150,
            tools=TOOLS
        )
        return followup_response.choices[0].message.content.strip()

    # If no tool call, return the model's message content
    return message.content.strip()
