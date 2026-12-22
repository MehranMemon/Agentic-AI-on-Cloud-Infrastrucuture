import os
import json

from dotenv import load_dotenv
from google import genai

from database import save_history

from tools import (
    calculate,
    convert_units,
    analyze_text,
    retrieve_history,
    search_history,
    get_system_time
)

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env")

client = genai.Client(api_key=API_KEY)


# Tool 1: Calculator
def calculator_tool(expression: str):
    """Calculate a mathematical expression."""
    return calculate(expression)


# Tool 2: Unit converter
def unit_converter_tool(
    value: float,
    unit_from: str,
    unit_to: str
):
    """Convert between supported measurement units."""
    return convert_units(value, unit_from, unit_to)


# Tool 3: Text analyzer
def text_analyzer_tool(text: str):
    """Analyze text and return statistics."""
    return analyze_text(text)


# Tool 4: Retrieve database history
def retrieve_history_tool():
    """Retrieve recent saved interactions."""
    return json.dumps(retrieve_history(), default=str)


# Tool 5: Search database history
def search_history_tool(keyword: str):
    """Search recent saved interactions."""
    return json.dumps(search_history(keyword), default=str)


# Tool 6: System time
def system_time_tool():
    """Get the server's current date and time."""
    return get_system_time()


AVAILABLE_GEMINI_TOOLS = [
    calculator_tool,
    unit_converter_tool,
    text_analyzer_tool,
    retrieve_history_tool,
    search_history_tool,
    system_time_tool
]


def ask_agent(instruction):

    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config={
            "tools": AVAILABLE_GEMINI_TOOLS
        }
    )

    response = chat.send_message(instruction)

    answer = (
        response.text
        or "The agent could not generate a text response."
    )

    save_history(
        instruction,
        "Gemini automatic function calling",
        answer
    )

    return answer