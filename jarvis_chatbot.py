from __future__ import annotations

import os
from openai import OpenAI


def main() -> None:
    """Simple command-line Jarvis chatbot using OpenAI's Chat API."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY environment variable not set")

    client = OpenAI(api_key=api_key)

    print("Jarvis AI Chatbot. Type 'exit' to quit.")
    history = []
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nJarvis: Goodbye!")
            break

        if user_input.lower() in {"exit", "quit"}:
            print("Jarvis: Goodbye!")
            break

        history.append({"role": "user", "content": user_input})
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=history,
        )
        answer = response.choices[0].message.content
        print(f"Jarvis: {answer}")
        history.append({"role": "assistant", "content": answer})


if __name__ == "__main__":
    main()
