"""Local revision storage with role checks; caller must authenticate identities."""
import sqlite3,json
from contextlib import closing
class Workspace:
    def __init__(self,path):
        self.path=path
        with closing(sqlite3.connect(path)) as c, c:
            c.executescript("CREATE TABLE IF NOT EXISTS members(project TEXT,user TEXT,role TEXT,PRIMARY KEY(project,user)); CREATE TABLE IF NOT EXISTS revisions(project TEXT,version INTEGER,author TEXT,payload TEXT,created TEXT DEFAULT CURRENT_TIMESTAMP,PRIMARY KEY(project,version));")
    def create(self,project,owner):
        if not project.strip() or not owner.strip(): raise ValueError("Missing identity")
        with closing(sqlite3.connect(self.path)) as c,c:
            c.execute("BEGIN IMMEDIATE")
            if c.execute("SELECT 1 FROM members WHERE project=?",(project,)).fetchone(): raise ValueError("Project exists")
            c.execute("INSERT INTO members VALUES(?,?,?)",(project,owner,"owner"))
    def _role(self,c,project,user,allowed):
        row=c.execute("SELECT role FROM members WHERE project=? AND user=?",(project,user)).fetchone()
        if not row or row[0] not in allowed: raise PermissionError("Access denied")
    def grant(self,project,owner,user,role):
        if role not in ("editor","viewer") or not user.strip() or user==owner: raise ValueError("Invalid grant")
        with closing(sqlite3.connect(self.path)) as c,c:
            c.execute("BEGIN IMMEDIATE")
            self._role(c,project,owner,("owner",))
            c.execute("INSERT INTO members VALUES(?,?,?) ON CONFLICT(project,user) DO UPDATE SET role=excluded.role",(project,user,role))
    def save(self,project,user,payload,expected_version):
        body=json.dumps(payload,ensure_ascii=False,allow_nan=False)
        with closing(sqlite3.connect(self.path)) as c,c:
            c.execute("BEGIN IMMEDIATE")
            self._role(c,project,user,("owner","editor"))
            current=c.execute("SELECT COALESCE(MAX(version),0) FROM revisions WHERE project=?",(project,)).fetchone()[0]
            if current!=expected_version: raise ValueError("Revision conflict")
            c.execute("INSERT INTO revisions(project,version,author,payload) VALUES(?,?,?,?)",(project,current+1,user,body))
            return current+1
    def load(self,project,user,version):
        with closing(sqlite3.connect(self.path)) as c,c:
            self._role(c,project,user,("owner","editor","viewer"))
            row=c.execute("SELECT payload FROM revisions WHERE project=? AND version=?",(project,version)).fetchone()
            if not row: raise KeyError("Revision not found")
            return json.loads(row[0])
    def backup(self,destination):
        # Administrator-only local operation; destination must be trusted.
        from pathlib import Path
        if Path(destination).resolve()==Path(self.path).resolve(): raise ValueError("Backup must differ from source")
        with closing(sqlite3.connect(self.path)) as source, closing(sqlite3.connect(destination)) as target:
            source.backup(target)
