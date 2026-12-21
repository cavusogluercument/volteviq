import unittest,tempfile
from pathlib import Path
from workspace import Workspace
class WorkspaceTests(unittest.TestCase):
    def test_revisions(self):
        with tempfile.TemporaryDirectory() as d:
            w=Workspace(str(Path(d)/"main.db"))
            w.create("P","owner"); w.grant("P","owner","reader","viewer")
            self.assertEqual(w.save("P","owner",{"length":50},0),1)
            self.assertEqual(w.save("P","owner",{"length":60},1),2)
            self.assertEqual(w.load("P","reader",1),{"length":50})
            with self.assertRaises(PermissionError): w.save("P","reader",{},2)
            with self.assertRaises(ValueError): w.save("P","owner",{},1)
            w.backup(str(Path(d)/"backup.db"))
            self.assertEqual(Workspace(str(Path(d)/"backup.db")).load("P","reader",2),{"length":60})
