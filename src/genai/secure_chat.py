import argparse

from src.genai.agent import format_call
from src.genai.chat import trim_history
from src.genai.secure_agent import answer, new_secure_history


def main():
    parser = argparse.ArgumentParser(description="Chat with the guarded ShopSmart agent.")
    parser.add_argument("--role", choices=["customer", "staff"], default="customer")
    parser.add_argument("--customer", type=int, default=1, help="the signed-in customer's id")
    args = parser.parse_args()

    session = {"role": args.role, "customer_id": args.customer}
    history = new_secure_history()
    print(f"Guarded agent ready as {args.role} (customer id {args.customer}). Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        if not user_input:
            continue

        reply, trace = answer(history, user_input, session)
        for entry in trace:
            if "tool" in entry:
                print(f"  [tool] {format_call(entry)}")
            else:
                print(f"  [guard] {entry['guard']}: {entry['reason']}")
        print(f"\nAssistant: {reply}\n")

        history.append({"role": "user", "content": user_input})
        history.append({"role": "assistant", "content": reply})
        history = trim_history(history)


if __name__ == "__main__":
    main()
