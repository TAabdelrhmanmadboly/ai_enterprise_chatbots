"""Turn results into natural language."""

import json
from shared import llm_client
from inventory_bot import prompts


def _serialize(v):
    return v.isoformat() if hasattr(v, "isoformat") else v


def respond_query(question: str, rows: list[dict], columns: list[str]) -> str:
    data = json.dumps([{k: _serialize(v) for k, v in r.items()} for r in rows[:30]], default=str)
    msg = prompts.ANSWER_USER.format(q=question, data=data or "No rows")
    try:
        return llm_client.chat(
            [{"role": "system", "content": prompts.ANSWER_SYSTEM}, {"role": "user", "content": msg}],
            temperature=0.3,
        )
    except Exception:
        return f"Found {len(rows)} row(s)."


def respond_chitchat(user_msg: str) -> str:
    try:
        return llm_client.chat(
            [{"role": "system", "content": prompts.CHITCHAT_SYSTEM}, {"role": "user", "content": user_msg}],
            temperature=0.5,
        )
    except Exception:
        return "Hello! How can I help with inventory?"
