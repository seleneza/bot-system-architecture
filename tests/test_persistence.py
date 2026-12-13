import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("excerpt", Path(__file__).resolve().parents[1] / "persistence_excerpt.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class PersistenceTests(unittest.TestCase):
    def test_write_and_replace(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            module._atomic_write_json(str(path), {"instrument": "ASSET_A", "state": "observing"})
            self.assertEqual(json.loads(path.read_text())["instrument"], "ASSET_A")
            module._atomic_write_json(str(path), {"state": "updated"})
            self.assertEqual(json.loads(path.read_text()), {"state": "updated"})
            self.assertEqual(list(Path(directory).iterdir()), [path])

    def test_failed_replace_preserves_original_and_cleans_temporary_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            module._atomic_write_json(str(path), {"state": "previous"})
            original = path.read_bytes()
            with patch.object(module.os, "replace", side_effect=OSError("synthetic failure")):
                with self.assertRaises(OSError):
                    module._atomic_write_json(str(path), {"state": "next"})
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(list(Path(directory).iterdir()), [path])

if __name__ == "__main__":
    unittest.main()
