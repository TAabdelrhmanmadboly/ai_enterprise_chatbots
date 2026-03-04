"""Inventory Chatbot - terminal only."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shared import config as cfg
from shared.utils import setup_logging
from inventory_bot.state_machine import run

def main():
    setup_logging()
    db = cfg.get_db_path(ROOT)
    if not db.exists():
        print(f"DB not found: {db}. Run: python data/seed_data.py")
        sys.exit(1)
    print("Inventory Chatbot. Type 'exit' to quit.\n")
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
        print("Bot:", run(user, db), "\n")

if __name__ == "__main__":
    main()
