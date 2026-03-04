"""Classify add | inquire | update | delete."""

import re
from shared import llm_client
from graph_bot.prompts import INTENT


def classify(text: str) -> str:
    t = text.strip().lower()
    if re.search(r"\b(delete|remove)\b", t):
        return "delete"
    if re.search(r"\badd\b", t) and (re.search(r"\b(person|named)\b", t) or "a person" in t):
        return "add"
    try:
        out = llm_client.chat(
            [{"role": "system", "content": INTENT}, {"role": "user", "content": text}],
            temperature=0,
        )
        m = re.search(r"\b(add|inquire|update|delete)\b", out.strip().lower())
        return m.group(1) if m else "inquire"
    except Exception:
        return "inquire"
