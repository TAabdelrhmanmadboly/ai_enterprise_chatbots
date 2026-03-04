"""NL -> SQL (SELECT only)."""

import re
from shared import llm_client
from inventory_bot import prompts

BLOCKED = {"INSERT", "UPDATE", "DELETE", "DROP", "TRUNCATE", "ALTER", "CREATE"}


def _extract_sql(text: str) -> str | None:
    text = text.strip()
    for pat in [r"```sql\s*(.*?)\s*```", r"```\s*(.*?)\s*```"]:
        m = re.search(pat, text, re.DOTALL | re.IGNORECASE)
        if m:
            text = m.group(1).strip()
    first = text.split(";")[0].strip()
    if "SELECT" in first.upper():
        start = first.upper().index("SELECT")
        first = first[start:]
    return first if first.upper().startswith("SELECT") else None


def _is_safe(sql: str) -> bool:
    u = re.sub(r"--[^\n]*", "", sql.upper())
    u = re.sub(r"/\*.*?\*/", "", u, flags=re.DOTALL)
    if not u.strip().startswith("SELECT"):
        return False
    for kw in BLOCKED:
        if re.search(rf"\b{kw}\b", u):
            return False
    return True


def generate_sql(question: str) -> str | None:
    msg = prompts.SQL_USER.format(q=question)
    out = llm_client.chat(
        [{"role": "system", "content": prompts.SQL_SYSTEM}, {"role": "user", "content": msg}],
        temperature=0.1,
    )
    sql = _extract_sql(out)
    return sql if sql and _is_safe(sql) else None
