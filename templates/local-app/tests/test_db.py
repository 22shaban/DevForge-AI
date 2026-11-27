"""Unit tests for backend/db.py using Python standard library only."""

from pathlib import Path
import sys
import tempfile
import unittest

BACKEND_DIR = Path(__file__).resolve().parent.parent / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

import db  # noqa: E402


class TestDatabaseHelpers(unittest.TestCase):
    """Verify SQLite initialization and parameterized CRUD helpers."""

    def test_init_create_list_delete(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = Path(tmpdir) / "test.db"
            db.init_db(db_path)

            self.assertEqual(db.list_items(db_path), [])

            created = db.create_item(db_path, "Learn SQLite")
            self.assertEqual(created["title"], "Learn SQLite")
            self.assertIsInstance(created["id"], int)

            items = db.list_items(db_path)
            self.assertEqual(len(items), 1)
            self.assertEqual(items[0]["title"], "Learn SQLite")

            self.assertTrue(db.delete_item(db_path, created["id"]))
            self.assertFalse(db.delete_item(db_path, created["id"]))
            self.assertEqual(db.list_items(db_path), [])


if __name__ == "__main__":
    unittest.main()
