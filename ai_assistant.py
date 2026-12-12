
import json
import os
import urllib.request
import urllib.error

from tool_registry import execute_tool
from response_generator import generate_response

API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL = "openrouter/free"

SYSTEM_PROMPT = """
You are HardwareGPT, a laptop hardware assistant.

Answer hardware questions using the available hardware tools.
Choose the appropriate tool based on the user's question.
Never invent hardware values.
Only describe information returned by the tools.
If information is unavailable, explain that clearly.
Use simple, understandable English.
Do not request or execute operating system commands.
"""

def load_api_key():
    # First, check environment variables
    key = os.environ.get("OPENROUTER_API_KEY")
    if key:
        return key

    # Then check Streamlit Cloud secrets
    try:
        import streamlit as st
        key = st.secrets.get("OPENROUTER_API_KEY")
        if key:
            return str(key)
    except Exception:
        pass

    # Finally, check the local .env file
    env_path = os.path.join(os.path.dirname(__file__), ".env")

    if not os.path.isfile(env_path):
        return None

    try:
        with open(env_path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line.startswith("OPENROUTER_API_KEY="):
                    return line.split("=", 1)[1].strip("\"'")

    except OSError:
        return None

    return None

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {},
                "additionalProperties": False
            }
        }
    }
    for name, description in [
        ("system_information", "Get operating system and RAM information."),
        ("cpu_information", "Get CPU model, cores and frequency."),
        ("disk_information", "Get total, used and free storage."),
        ("battery_information", "Get battery percentage and charging status."),
        ("gpu_information", "Get graphics card information.")
    ]
]

TOOLS_BY_NAME = {
    tool["function"]["name"]: tool for tool in TOOLS
}


def call_ai(messages):
    api_key = load_api_key()

    if not api_key:
        return {"error": "API key not found. Check your .env file."}

    payload = {
        "model": MODEL,
        "messages": messages,
        "tools": TOOLS,
        "tool_choice": "auto",
        "max_tokens": 300
    }

    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))

    except urllib.error.HTTPError as error:
        return {"error": f"AI service returned HTTP {error.code}."}
    except (urllib.error.URLError, TimeoutError):
        return {"error": "Unable to connect to the AI service."}
    except (json.JSONDecodeError, OSError):
        return {"error": "Unable to process the AI response."}


def local_fallback(question):
    """Answer using local hardware tools without depending on AI."""

    question_lower = question.lower()

    tool_mapping = {
        "system_information": ["ram", "memory", "system", "operating system", "os"],
        "cpu_information": ["cpu", "processor", "cores"],
        "disk_information": ["storage", "disk", "space", "drive"],
        "battery_information": ["battery", "charging", "charge"],
        "gpu_information": ["gpu", "graphics", "video card"]
    }

    for tool_name, keywords in tool_mapping.items():
        if any(keyword in question_lower for keyword in keywords):
            data = execute_tool(tool_name)
            return generate_response(question, data)

    return "The AI service is unavailable. Please ask a specific hardware question."




def ask_hardware_assistant(question, conversation_history=None):

    if conversation_history is None:
        conversation_history = []

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    messages.extend(conversation_history[-8:])

    messages.append({
        "role": "user",
        "content": question
    })

    for _ in range(3):

        response = call_ai(messages)

        if "error" in response:
            return local_fallback(question)

        try:
            message = response["choices"][0]["message"]
        except (KeyError, IndexError, TypeError):
            return local_fallback(question)

        tool_calls = message.get("tool_calls")

        if not tool_calls:
            content = message.get("content")

            if isinstance(content, str) and content.strip():
                conversation_history.extend([
                    {"role": "user", "content": question},
                    {"role": "assistant", "content": content.strip()}
                ])
                return content.strip()

            return local_fallback(question)

        messages.append(message)

        for tool_call in tool_calls:

            tool_id = tool_call.get("id")

            if not isinstance(tool_id, str) or not tool_id:
                return local_fallback(question)

            try:
                function = tool_call["function"]
                tool_name = function["name"]
                arguments = json.loads(function["arguments"])

                if not isinstance(arguments, dict) or arguments:
                    result = {"error": "Invalid tool arguments."}

                elif tool_name not in TOOLS_BY_NAME:
                    result = {"error": "This tool is not allowed."}

                else:
                    result = execute_tool(tool_name)

            except (KeyError, TypeError, ValueError):
                result = {"error": "Invalid tool request."}

            messages.append({
                "role": "tool",
                "tool_call_id": tool_id,
                "content": json.dumps(result)
            })

    return local_fallback(question)
