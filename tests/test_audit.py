import importlib.util
import tempfile
import unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1]/'plugins/agentic-web-ready/skills/agentic-web-ready/scripts/audit.py'
spec = importlib.util.spec_from_file_location('audit', path)
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)

class AuditTests(unittest.TestCase):
    def test_hints_and_no_false_pass(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p/'robots.txt').write_text('User-agent: OAI-SearchBot')
            (p/'app.ts').write_text('document.modelContext;')
            result = audit.scan(p)
            self.assertEqual(result['hints']['D2 robots'], ['robots.txt'])
            self.assertEqual(result['hints']['A3 WebMCP'], ['app.ts'])
            self.assertEqual(result['status'], 'unverified')
    def test_skip_hidden_sensitive_symlinks_and_dependencies(self):
        with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as outside:
            p = Path(d)
            (p/'.env.json').write_text('schema.org')
            (p/'credentials.json').write_text('schema.org')
            (p/'node_modules').mkdir()
            (p/'node_modules'/'lib.js').write_text('schema.org')
            target = Path(outside)/'outside.js'
            target.write_text('schema.org')
            (p/'linked.js').symlink_to(target)
            self.assertEqual(audit.scan(p)['files_scanned'], 0)
    def test_empty_project(self):
        with tempfile.TemporaryDirectory() as d:
            result = audit.scan(d)
            self.assertFalse(any(result['hints'].values()))
            self.assertEqual(result['status'], 'unverified')

if __name__ == '__main__':
    unittest.main()
