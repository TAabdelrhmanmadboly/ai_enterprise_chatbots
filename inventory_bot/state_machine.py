"""Inventory flow: chitchat vs SQL (generate -> execute -> correct once -> respond)."""

from pathlib import Path

from inventory_bot.responder import respond_chitchat, respond_query
from inventory_bot.sql_corrector import correct_sql
from inventory_bot.sql_executor import execute
from inventory_bot.sql_generator import generate_sql

CHITCHAT = {"hello", "hi", "hey", "thanks", "thank you", "goodbye", "bye", "how are you"}


def is_chitchat(text: str) -> bool:
    t = text.strip().lower()
    return t in CHITCHAT or any(t.startswith(x) for x in ["hello", "hi ", "hey ", "thanks", "thank ", "goodbye", "bye "])


def run(user_input: str, db_path: Path | str) -> str:
    if is_chitchat(user_input):
        return respond_chitchat(user_input)

    sql = generate_sql(user_input)
    if not sql:
        return "I couldn't form a query. Try rephrasing."

    for attempt in range(2):
        try:
            rows, cols = execute(db_path, sql)
            return respond_query(user_input, rows, cols)
        except Exception as e:
            err = str(e)
            if attempt == 0:
                sql = correct_sql(sql, err)
                if not sql:
                    break
            else:
                break
    return f"Query failed: {err}. Try rephrasing."
