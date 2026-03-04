"""Fix failed SQL using LLM."""

from shared import llm_client
from inventory_bot import prompts
from inventory_bot.sql_generator import _extract_sql, _is_safe


def correct_sql(sql: str, err: str) -> str | None:
    msg = prompts.FIX_SQL_USER.format(err=err, sql=sql)
    out = llm_client.chat(
        [{"role": "system", "content": prompts.FIX_SQL_SYSTEM}, {"role": "user", "content": msg}],
        temperature=0.1,
    )
    fixed = _extract_sql(out)
    return fixed if fixed and _is_safe(fixed) else None
