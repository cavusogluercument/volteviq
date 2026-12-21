"""Local SQLite project registry."""
import os
import sqlite3
from contextlib import closing
from pathlib import Path

def project_db_path(home=None):
    """Preserve the existing registry after the brand change; do not move it."""
    override = os.environ.get("VOLTEVIQ_DATA_DIR")
    if override:
        return Path(override).expanduser() / "projects.db"
    root = Path.home() if home is None else Path(home)
    legacy = root / ".voltrivex" / "projects.db"
    return legacy if legacy.is_file() else root / ".volteviq" / "projects.db"


class ProjectStore:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS projects (id INTEGER PRIMARY KEY, name TEXT NOT NULL, kind TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)")
    def create(self, name, kind):
        name, kind = name.strip(), kind.strip()
        if not name or not kind:
            raise ValueError("Project name and type are required")
        with closing(sqlite3.connect(self.path)) as db, db:
            return db.execute("INSERT INTO projects(name,kind) VALUES (?,?)",(name,kind)).lastrowid
    def list(self):
        with closing(sqlite3.connect(self.path)) as db:
            db.row_factory = sqlite3.Row
            return [dict(row) for row in db.execute("SELECT * FROM projects ORDER BY id DESC")]
