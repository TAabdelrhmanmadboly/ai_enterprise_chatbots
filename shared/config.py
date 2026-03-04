"""Config from environment."""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
NEO4J_URI = os.getenv("NEO4J_URI", "neo4j://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USERNAME", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "")
INVENTORY_DB = os.getenv("INVENTORY_DB_PATH", "data/inventory.db")


def get_db_path(project_root: Path) -> Path:
    p = Path(INVENTORY_DB)
    return project_root / p if not p.is_absolute() else p
