import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from projects import ProjectStore
class ProjectTests(unittest.TestCase):
    def test_persistence(self):
        with TemporaryDirectory() as tmp:
            path=Path(tmp)/"projects.db"
            store=ProjectStore(path)
            key=store.create("Demo","AG")
            self.assertEqual(ProjectStore(path).list()[0]["id"],key)
    def test_blank(self):
        with TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                ProjectStore(Path(tmp)/"projects.db").create(" ","AG")

    def test_brand_change_preserves_legacy_registry(self):
        from unittest.mock import patch
        from projects import project_db_path
        with TemporaryDirectory() as tmp, patch.dict("os.environ", {}, clear=True):
            home = Path(tmp)
            self.assertEqual(project_db_path(home), home / ".volteviq" / "projects.db")
            old = home / ".voltrivex" / "projects.db"
            ProjectStore(old).create("Existing", "AG")
            self.assertEqual(project_db_path(home), old)
            self.assertEqual(ProjectStore(project_db_path(home)).list()[0]["name"], "Existing")

    def test_explicit_data_directory(self):
        from unittest.mock import patch
        from projects import project_db_path
        with TemporaryDirectory() as tmp, patch.dict("os.environ", {"VOLTEVIQ_DATA_DIR": tmp}):
            self.assertEqual(project_db_path(), Path(tmp) / "projects.db")
