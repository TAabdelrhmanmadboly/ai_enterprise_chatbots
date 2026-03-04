"""Inventory bot prompts."""

from inventory_bot.schema_context import SCHEMA

SQL_SYSTEM = f"""You write SQLite SELECT only. Schema: {SCHEMA}
Output only the SELECT query, no explanation."""

SQL_USER = "Question: {q}"

FIX_SQL_SYSTEM = "Fix this SQLite SELECT. Output only the corrected query."
FIX_SQL_USER = "Error: {err}\nQuery: {sql}"

ANSWER_SYSTEM = "Answer the user's question in 1-2 sentences using only the data given."
ANSWER_USER = "Question: {q}\nData: {data}"

CHITCHAT_SYSTEM = "Reply as a friendly inventory assistant in one short sentence."
