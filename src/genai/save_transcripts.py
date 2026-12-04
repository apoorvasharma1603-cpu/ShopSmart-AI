import json
import time
from pathlib import Path

from src.genai.agent import new_history, run_agent

DOCS = Path(__file__).resolve().parent.parent.parent / "docs"

CONVERSATIONS = {
    "demo_transcript_1.md": (
        "Demo 1: order support",
        ["Hi! Can you check order 4821 for me?", "And what about order 4823?", "Thanks, that is all."],
    ),
    "demo_transcript_2.md": (
        "Demo 2: stock planning",
        [
            "Forecast the number of orders for the next 7 days.",
            "How many units of LOTION-400 should we order to cover 7 days after delivery?",
            "And for SHAMP-250?",
        ],
    ),
}


def run_conversation(title, turns):
    """Run a short conversation with memory and return it as markdown text."""
    history = new_history()
    lines = [f"# {title}", ""]
    for user_message in turns:
        answer, trace = run_agent(history, user_message)
        lines += [f"**You:** {user_message}", ""]
        for entry in trace:
            arguments = json.dumps(json.loads(entry["arguments"] or "{}"))
            lines += [f"> Tool call: `{entry['tool']}({arguments})`", f"> Result: `{entry['result']}`", ""]
        lines += [f"**Assistant:** {answer}", ""]
        history.append({"role": "user", "content": user_message})
        history.append({"role": "assistant", "content": answer})
        time.sleep(1)
    return "\n".join(lines)


if __name__ == "__main__":
    DOCS.mkdir(exist_ok=True)
    for filename, (title, turns) in CONVERSATIONS.items():
        (DOCS / filename).write_text(run_conversation(title, turns), encoding="utf-8")
        print(f"Saved docs/{filename}")
