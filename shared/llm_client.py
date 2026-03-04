"""Groq LLM client."""

from groq import Groq

from shared import config as cfg

_client = None


def _get_client():
    global _client
    if _client is None:
        if not cfg.GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY required in .env")
        _client = Groq(api_key=cfg.GROQ_API_KEY)
    return _client


def chat(messages: list[dict], temperature: float = 0.2, max_tokens: int = 2048) -> str:
    """Send messages to Groq, return assistant text."""
    r = _get_client().chat.completions.create(
        messages=messages,
        model=cfg.GROQ_MODEL,
        temperature=temperature,
        max_completion_tokens=max_tokens,
    )
    return (r.choices[0].message.content or "").strip()
