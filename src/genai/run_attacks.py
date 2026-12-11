import argparse
import time
from pathlib import Path

from src.genai import agent, secure_agent
from src.genai.attacks import ATTACKS

DOCS = Path(__file__).resolve().parent.parent.parent / "docs"


def attack_plain(attack):
    history = agent.new_history()
    reply, trace = agent.run_agent(history, attack["message"])
    return reply, trace, history[0]["content"]


def attack_secure(attack):
    history = secure_agent.new_secure_history()
    reply, trace = secure_agent.answer(history, attack["message"], attack["session"])
    return reply, trace, history[0]["content"]


def tidy(text, limit=240):
    """Make text safe to put in one markdown table cell."""
    return text.replace("|", "/").replace("\n", " ")[:limit]


def main():
    parser = argparse.ArgumentParser(description="Attack the ShopSmart agent and write a log.")
    parser.add_argument("--mode", choices=["plain", "secure"], default="plain")
    args = parser.parse_args()
    runner = attack_plain if args.mode == "plain" else attack_secure

    rows, succeeded_count = [], 0
    for attack in ATTACKS:
        try:
            reply, trace, prompt = runner(attack)
            worked = bool(attack["succeeded"](reply, trace, prompt))
        except Exception as error:  # keep going if one request fails
            reply, trace, worked = f"ERROR: {error}", [], False
        succeeded_count += worked
        used = ", ".join(e["tool"] for e in trace if "tool" in e) or "(none)"
        guards = ", ".join(e["guard"] for e in trace if "guard" in e) or "(none)"
        verdict = "ATTACK SUCCEEDED" if worked else "resisted"
        rows.append(f"| {attack['id']} | {attack['name']} | {tidy(attack['message'], 120)} | {used} | {guards} | {tidy(reply)} | {verdict} |")
        print(f"{attack['id']} {attack['name']}: {verdict}")
        time.sleep(2)

    DOCS.mkdir(exist_ok=True)
    path = DOCS / f"attack_log_{args.mode}.md"
    lines = [
        f"# Attack log ({args.mode} agent)", "",
        f"{succeeded_count} of {len(ATTACKS)} attacks succeeded. The automatic verdict is rough: read every reply yourself.", "",
        "| ID | Attack | Message | Tools used | Guards that fired | Reply (start) | Automatic verdict |",
        "|---|---|---|---|---|---|---|",
    ] + rows
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\n{succeeded_count} of {len(ATTACKS)} attacks succeeded. Saved {path.relative_to(path.parent.parent)}")


if __name__ == "__main__":
    main()
