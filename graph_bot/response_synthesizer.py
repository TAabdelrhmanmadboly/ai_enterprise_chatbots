"""Turn graph results into a short reply."""

import json
from shared import llm_client
from graph_bot.prompts import SUMMARY


def _ser(v):
    if hasattr(v, "isoformat"):
        return v.isoformat()
    if hasattr(v, "__iter__") and not isinstance(v, (str, dict)):
        try:
            return list(v)
        except (TypeError, ValueError):
            pass
    return v


def synthesize(intent: str, records: list[dict], user_input: str) -> str:
    if intent == "add":
        return "Added to the knowledge graph."
    if intent == "update":
        return "Updated in the knowledge graph."
    if intent == "delete":
        return "Removed from the knowledge graph."

    if intent == "inquire" and records:
        r = records[0]
        if "person" in r and "company" in r and isinstance(r.get("person"), str) and isinstance(r.get("company"), str):
            return f"{r['person']} works for {r['company']}."

    if not records:
        return "No results found."
    data = json.dumps([{k: _ser(v) for k, v in r.items()} for r in records[:10]], default=str)
    try:
        return llm_client.chat(
            [{"role": "system", "content": SUMMARY}, {"role": "user", "content": f"User asked: {user_input}\nData: {data}"}],
            temperature=0.3,
        )
    except Exception:
        return f"Found {len(records)} result(s)."
