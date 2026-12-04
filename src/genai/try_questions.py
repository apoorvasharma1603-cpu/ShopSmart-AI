import time

from src.genai.agent import new_history, run_agent

QUESTIONS = [
    "What is the status of order 4821?",
    "How likely is a customer to leave if they joined 3 months ago, pay 95 a month, have had 5 support tickets and 3 late payments, use the app very little (0.1) and are on a monthly contract?",
    "Forecast the number of orders for the next 5 days.",
    "How many units of SHAMP-250 should we order to cover 7 days after delivery?",
    "Which is more urgent to reorder: LOTION-400 or SHAMP-250? Cover 7 days.",
    "Is order 9999 on its way?",
    "Forecast demand for -3 days.",
    "Write me a poem about the ocean.",
]

for number, question in enumerate(QUESTIONS, start=1):
    answer, trace = run_agent(new_history(), question)  # a fresh conversation each time
    tools_used = [entry["tool"] for entry in trace] or ["(none)"]
    print(f"--- Question {number} ---")
    print(f"Asked:      {question}")
    print(f"Tools used: {', '.join(tools_used)}")
    print(f"Answer:     {answer}\n")
    time.sleep(1)  # be gentle with the free tier's rate limit
