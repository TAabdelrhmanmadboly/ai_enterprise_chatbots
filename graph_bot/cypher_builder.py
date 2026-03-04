"""Build parameterized Cypher from intent + user message."""

import json
import re
from shared import llm_client
from graph_bot import prompts

BLOCKED = [r"\bEXPLAIN\b", r"\bPROFILE\b", r"\bCALL\s+dbms\.", r"\bCALL\s+apoc\.", r"\bCALL\s+gds\."]

PROMPTS = {"inquire": prompts.INQUIRE, "update": prompts.UPDATE}


def _extract_json(text: str) -> dict | None:
    text = text.strip()
    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
    if m:
        text = m.group(1)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        m = re.search(r"\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}", text, re.DOTALL)
        if m:
            try:
                return json.loads(m.group(0))
            except json.JSONDecodeError:
                pass
    return None


def _safe(q: str) -> bool:
    u = q.upper()
    return not any(re.search(p, u, re.I) for p in BLOCKED)


def build(intent: str, user_input: str) -> tuple[str, dict] | None:
    if intent == "add":
        out = llm_client.chat(
            [{"role": "system", "content": prompts.ADD_EXTRACT}, {"role": "user", "content": user_input}],
            temperature=0,
        )
        data = _extract_json(out)
        if data and "personName" in data and "companyName" in data:
            return (
                prompts.ADD_PERSON_WORKS_AT_QUERY,
                {"personName": str(data["personName"]).strip(), "companyName": str(data["companyName"]).strip()},
            )
        return None
    if intent == "delete":
        out = llm_client.chat(
            [{"role": "system", "content": prompts.DELETE_EXTRACT}, {"role": "user", "content": user_input}],
            temperature=0,
        )
        data = _extract_json(out)
        if data and "name" in data:
            return (prompts.DELETE_PERSON_QUERY, {"name": str(data["name"]).strip()})
        return None
    if intent not in PROMPTS:
        return None
    out = llm_client.chat(
        [{"role": "system", "content": PROMPTS[intent]}, {"role": "user", "content": user_input}],
        temperature=0.1,
    )
    data = _extract_json(out)
    if not data or "query" not in data:
        return None
    query = data["query"].strip()
    params = data.get("params") if isinstance(data.get("params"), dict) else {}
    return (query, params) if _safe(query) else None
