from pathlib import Path

from src.genai.config import client, MODEL
from src.genai.tools import TOOL_DEFINITIONS, run_tool

PROMPT_PATH = Path(__file__).parent / "prompts" / "shopsmart_agent_system.txt"
MAX_STEPS = 5  # the most model requests we allow for one customer message
GIVE_UP = "Sorry, I could not finish that request. Please try again, or contact human support."


def new_history(prompt_path=PROMPT_PATH):
    """A fresh conversation that holds only the system prompt."""
    return [{"role": "system", "content": Path(prompt_path).read_text(encoding="utf-8").strip()}]


def run_agent(history, user_message, tools=TOOL_DEFINITIONS, runner=run_tool, max_steps=MAX_STEPS):
    """Answer one message, calling tools as the model asks.

    history: the earlier messages (the system prompt plus plain user/assistant text).
        This function does not change it.
    user_message: what the user just said.
    tools: the tool descriptions to show the model.
    runner: the function that actually runs a tool: runner(name, arguments) -> JSON text.
    max_steps: stop after this many requests to the model.

    Returns (answer, trace). The trace has one entry for every tool call.
    """
    messages = list(history) + [{"role": "user", "content": user_message}]
    trace = []

    for step in range(1, max_steps + 1):
        extra = {"tools": tools, "tool_choice": "auto"} if tools else {}
        response = client.chat.completions.create(
            model=MODEL, messages=messages, temperature=0.2, **extra
        )
        message = response.choices[0].message

        if not message.tool_calls:  # no tool needed: this is the final answer
            return message.content or "", trace

        # Keep the model's request in the conversation, exactly as it asked for it.
        messages.append({
            "role": "assistant",
            "content": message.content or "",
            "tool_calls": [
                {
                    "id": call.id,
                    "type": "function",
                    "function": {"name": call.function.name, "arguments": call.function.arguments},
                }
                for call in message.tool_calls
            ],
        })

        # Run each requested tool, and hand each result back with the matching id.
        for call in message.tool_calls:
            result = runner(call.function.name, call.function.arguments)
            trace.append({
                "step": step,
                "tool": call.function.name,
                "arguments": call.function.arguments,
                "result": result,
            })
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})

    return GIVE_UP, trace  # the model kept asking for tools: stop here


def format_call(entry, width=100):
    """One readable line for a tool call in the trace."""
    result = entry["result"]
    if len(result) > width:
        result = result[:width] + "..."
    return f"{entry['tool']}({entry['arguments']}) -> {result}"
