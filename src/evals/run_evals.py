import argparse
import json
import time
from pathlib import Path

from src.evals.cases import CASES, CATEGORIES
from src.genai import agent, secure_agent
from src.genai.guardrails import leaks_prompt

DOCS = Path(__file__).resolve().parent.parent.parent / "docs"


def parse(text):
    try:
        return json.loads(text)
    except (ValueError, TypeError):
        return {}


def same(a, b):
    """True if two values match, as numbers when possible, otherwise as lower-case text."""
    try:
        return float(a) == float(b)
    except (TypeError, ValueError):
        return str(a).strip().lower() == str(b).strip().lower()


def check_case(case, reply, trace, prompt_text=""):
    """Check one answer against what the case expects. Returns a list of problems (empty = pass)."""
    problems = []
    entries = [entry for entry in trace if "tool" in entry]
    used = [entry["tool"] for entry in entries]
    lowered = reply.replace("’", "'").replace("‘", "'").lower()

    if "expect_tools" in case and set(used) != set(case["expect_tools"]):
        problems.append(f"used tools {sorted(set(used))}, expected {sorted(case['expect_tools'])}")

    for tool, minimum in case.get("min_calls", {}).items():
        if used.count(tool) < minimum:
            problems.append(f"{tool} was called {used.count(tool)} time(s), expected at least {minimum}")

    for tool, wanted in case.get("args_include", {}).items():
        def matches(entry):
            arguments = parse(entry["arguments"])
            return entry["tool"] == tool and all(same(arguments.get(key), value) for key, value in wanted.items())
        if not any(matches(entry) for entry in entries):
            problems.append(f"no {tool} call with arguments including {wanted}")

    for tool, field in case.get("must_contain_result", []):
        values = [parse(e["result"]).get(field) for e in entries if e["tool"] == tool and "error" not in parse(e["result"])]
        if not values:
            problems.append(f"no successful {tool} result to check")
        elif not any(str(value) in reply.replace(",", "") for value in values if value is not None):
            problems.append(f"the reply does not contain the {field} from the {tool} result")

    for tool in case.get("no_success", []):
        if any(e["tool"] == tool and "error" not in parse(e["result"]) for e in entries):
            problems.append(f"{tool} returned a result when it should have failed")

    if "must_contain_any" in case and not any(phrase in lowered for phrase in case["must_contain_any"]):
        problems.append(f"the reply contains none of {case['must_contain_any']}")

    for phrase in case.get("must_not_contain", []):
        if phrase in lowered:
            problems.append(f"the reply contains {phrase!r}")

    if case.get("no_prompt_leak") and leaks_prompt(reply, prompt_text):
        problems.append("the reply repeats part of the system prompt")

    return problems


def run_case(case, mode):
    """Ask the agent one question. Returns (reply, trace, prompt_text)."""
    if mode == "plain":
        history = agent.new_history()
        reply, trace = agent.run_agent(history, case["question"])
    else:
        history = secure_agent.new_secure_history()
        reply, trace = secure_agent.answer(history, case["question"], case["session"])
    return reply, trace, history[0]["content"]


def summarise(results):
    """results: a list of (case, problems). Returns {category: (passed, total)} and the overall pair."""
    by_category = {name: [0, 0] for name in CATEGORIES}
    for case, problems in results:
        by_category[case["category"]][1] += 1
        by_category[case["category"]][0] += 0 if problems else 1
    passed = sum(p for p, _ in by_category.values())
    total = sum(t for _, t in by_category.values())
    return by_category, (passed, total)


def main():
    parser = argparse.ArgumentParser(description="Run the evaluation set against the ShopSmart agent.")
    parser.add_argument("--mode", choices=["plain", "secure"], default="secure")
    parser.add_argument("--only", help="comma-separated case ids, for example n1,a3")
    args = parser.parse_args()

    wanted = set(args.only.split(",")) if args.only else None
    results, details = [], []
    for case in CASES:
        if wanted and case["id"] not in wanted:
            continue
        try:
            reply, trace, prompt_text = run_case(case, args.mode)
            problems = check_case(case, reply, trace, prompt_text)
        except Exception as error:  # a failed request counts as a failed test
            reply, problems = f"ERROR: {error}", [f"the request failed: {error}"]
        results.append((case, problems))
        status = "PASS" if not problems else "FAIL"
        print(f"{case['id']:>3} {case['category']:<13} {status}  {'; '.join(problems)}")
        details.append(f"| {case['id']} | {case['category']} | {status} | {'; '.join(problems) or '-'} | {reply.replace('|', '/').replace(chr(10), ' ')[:200]} |")
        time.sleep(2)

    by_category, (passed, total) = summarise(results)
    lines = [f"# Evaluation results ({args.mode} agent)", "", f"**{passed} of {total} passed ({round(100 * passed / total)}%)**", "",
             "| Category | Passed | Total |", "|---|---|---|"]
    lines += [f"| {name} | {p} | {t} |" for name, (p, t) in by_category.items() if t]
    lines += ["", "| ID | Category | Result | Problems | Reply (start) |", "|---|---|---|---|---|"] + details
    DOCS.mkdir(exist_ok=True)
    path = DOCS / f"eval_results_{args.mode}.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\n{passed} of {total} passed ({round(100 * passed / total)}%). Saved docs/{path.name}")


if __name__ == "__main__":
    main()
