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
