from src.genai.agent import new_history, run_agent, format_call
from src.genai.chat import trim_history


def main():
    history = new_history()
    print("ShopSmart agent is ready. Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        if not user_input:
            continue

        answer, trace = run_agent(history, user_input)
        for entry in trace:
            print(f"  [tool] {format_call(entry)}")  # show which tools the model used
        print(f"\nAssistant: {answer}\n")

        # Remember only the plain question and answer, not the tool messages in between.
        history.append({"role": "user", "content": user_input})
        history.append({"role": "assistant", "content": answer})
        history = trim_history(history)


if __name__ == "__main__":
    main()
