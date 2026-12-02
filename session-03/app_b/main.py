"""Sage: a study coach you chat with in the terminal.

Run it from the terminal:
    python main.py
"""

import logging
from datetime import datetime

from model import ask_model, create_client
from storage import load_settings, save_session


def main():
    settings = load_settings()
    client = create_client()

    name = settings["assistant"]["name"]
    quit_words = settings["commands"]["quit"]
    session_id = datetime.now().strftime("%Y%m%d_%H%M%S")

    history = []
    turn = 0

    print(f"{name} is ready. Type a message, or '{quit_words[0]}' to leave.")

    while True:
        user_text = input("\nYou: ").strip()

        if user_text.lower() in quit_words:
            break
        if not user_text:
            print("(Type a message first.)")
            continue

        turn += 1
        history.append({"role": "user", "content": user_text})

        result = ask_model(client, settings, history)
        if "error" in result:
            history.pop()  # drop the unanswered message so history stays valid
            turn -= 1
            print(f"\n(Request failed: {result['error']} - see sage.log. Try again.)")
            continue

        history.append({"role": "assistant", "content": result["reply"]})
        print(f"\n{name}: {result['reply']}")
        if result["truncated"]:
            print("(reply cut off - raise model.max_tokens in settings.json)")

        if settings["display"].get("show_stats", False):
            print(
                f"[turn {turn}: sent {result['messages_sent']} messages, "
                f"{result['tokens_in']} tokens in, {result['tokens_out']} tokens out]"
            )

        save_session(settings, session_id, history)

    print(f"\nGoodbye! We talked for {turn} turns.")


if __name__ == "__main__":
    logging.basicConfig(
        filename="sage.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    try:
        main()
    except KeyboardInterrupt:
        print("\nGoodbye!")
