"""Graph Chatbot - terminal only."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shared.utils import setup_logging
from graph_bot.cypher_builder import build
from graph_bot.graph_executor import GraphExecutor
from graph_bot.intent_classifier import classify
from graph_bot.response_synthesizer import synthesize


def main():
    setup_logging()
    executor = GraphExecutor()
    try:
        print("Graph Chatbot. Add, ask, update, delete. Type 'exit' to quit.\n")
        while True:
            try:
                user = input("You: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nBye.")
                break
            if not user:
                continue
            if user.lower() in ("exit", "quit"):
                print("Bye.")
                break
            intent = classify(user)
            cypher = build(intent, user)
            if not cypher:
                print("Bot: I couldn't understand that. Try rephrasing.\n")
                continue
            query, params = cypher
            try:
                records, _ = executor.execute(query, params)
                print("Bot:", synthesize(intent, records, user), "\n")
            except Exception as e:
                print("Bot: Error —", e, "\n")
    finally:
        executor.close()


if __name__ == "__main__":
    main()
