"""Run Cypher on Neo4j."""

import re
from neo4j import GraphDatabase
from shared import config as cfg

BLOCKED = [r"\bEXPLAIN\b", r"\bPROFILE\b", r"\bCALL\s+dbms\.", r"\bCALL\s+apoc\.", r"\bCALL\s+gds\."]


def _safe(q: str) -> bool:
    return not any(re.search(p, q.upper(), re.I) for p in BLOCKED)


class GraphExecutor:
    def __init__(self):
        if not cfg.NEO4J_URI or not cfg.NEO4J_PASSWORD:
            raise ValueError("NEO4J_URI and NEO4J_PASSWORD required in .env")
        self._driver = GraphDatabase.driver(
            cfg.NEO4J_URI,
            auth=(cfg.NEO4J_USER, cfg.NEO4J_PASSWORD),
        )

    def close(self):
        self._driver.close()

    def execute(self, query: str, params: dict | None = None) -> tuple[list[dict], int]:
        if not _safe(query):
            raise ValueError("Blocked Cypher pattern")
        params = params or {}
        with self._driver.session() as session:
            result = session.run(query, params)
            records = [r.data() if hasattr(r, "data") else dict(r) for r in result]
            return records, len(records)
