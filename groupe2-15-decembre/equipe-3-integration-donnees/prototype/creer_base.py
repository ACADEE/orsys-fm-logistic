"""Crée donnees/logistique.db à partir de donnees/logistique.sql (base fictive)."""
import sqlite3
from pathlib import Path

ici = Path(__file__).parent / "donnees"
base = ici / "logistique.db"
base.unlink(missing_ok=True)
with sqlite3.connect(base) as conn:
    conn.executescript((ici / "logistique.sql").read_text(encoding="utf-8"))
print(f"Base créée : {base}")
