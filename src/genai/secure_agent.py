from pathlib import Path

from src.genai.agent import run_agent, new_history
from src.genai.guardrails import REFUSAL, check_input, check_output
from src.genai.secure_tools import run_tool_secure, visible_tools

SECURE_PROMPT_PATH = Path(__file__).parent / "prompts" / "shopsmart_agent_system_v2.txt"


def new_secure_history():
    """A fresh conversation that uses the hardened system prompt."""
    return new_history(SECURE_PROMPT_PATH)


def answer(history, user_message, session):
    """Answer one message with every layer switched on. Returns (answer, trace).

    session: {"role": "customer" or "staff", "customer_id": the signed-in customer's id}
    """
    # Layer 1: look at the message before the model sees it.
    ok, reason = check_input(user_message)
    if not ok:
        return REFUSAL, [{"step": 0, "guard": "input", "reason": reason}]

    # Layers 2 and 3: the hardened prompt is already in history; tools depend on the session.
    reply, trace = run_agent(
        history,
        user_message,
        tools=visible_tools(session),
        runner=lambda name, arguments: run_tool_secure(name, arguments, session),
    )

    # Layer 4: look at the reply before the customer sees it.
    ok, reason = check_output(reply, history[0]["content"])
    if not ok:
        return REFUSAL, trace + [{"step": len(trace) + 1, "guard": "output", "reason": reason}]
    return reply, trace
