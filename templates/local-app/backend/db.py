"""SQLite database helpers using Python standard library only."""

from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
import sqlite3


def init_db(db_path: str | Path) -> None:
    """Initialize the SQLite database and items table if they do not exist."""
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as conn:
        with conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )


def list_items(db_path: str | Path) -> list[dict]:
    """Return all items ordered from newest to oldest."""
    with closing(sqlite3.connect(db_path)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, title, created_at FROM items ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]


def create_item(db_path: str | Path, title: str) -> dict:
    """Insert a new item using a parameterized query and return it."""
    created_at = datetime.now(timezone.utc).isoformat()
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            cursor = conn.execute(
                "INSERT INTO items (title, created_at) VALUES (?, ?)",
                (title, created_at),
            )
            return {
                "id": cursor.lastrowid,
                "title": title,
                "created_at": created_at,
            }


def delete_item(db_path: str | Path, item_id: int) -> bool:
    """Delete an item by ID using a parameterized query."""
    with closing(sqlite3.connect(db_path)) as conn:
        with conn:
            cursor = conn.execute("DELETE FROM items WHERE id = ?", (item_id,))
            return cursor.rowcount > 0
