"""Run SELECT on SQLite."""

import re
import sqlite3
from pathlib import Path

BLOCKED = {"INSERT", "UPDATE", "DELETE", "DROP", "TRUNCATE", "ALTER", "CREATE"}


def _is_safe(sql: str) -> bool:
    u = re.sub(r"--[^\n]*", "", sql.upper())
    u = re.sub(r"/\*.*?\*/", "", u, flags=re.DOTALL)
    if not u.strip().startswith("SELECT"):
        return False
    if len([s for s in sql.split(";") if s.strip()]) > 1:
        return False
    for kw in BLOCKED:
        if re.search(rf"\b{kw}\b", u):
            return False
    return True


def execute(db_path: Path | str, sql: str) -> tuple[list[dict], list[str]]:
    if not _is_safe(sql):
        raise ValueError("Only SELECT allowed")
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    cur = conn.execute(sql)
    cols = [d[0] for d in cur.description] if cur.description else []
    rows = [dict(zip(cols, row)) for row in cur.fetchall()]
    conn.close()
    return rows, cols
