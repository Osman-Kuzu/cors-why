import subprocess, sys, tempfile, unittest
from pathlib import Path

class T(unittest.TestCase):
    def ask(self, origin, text):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "h.txt"
            path.write_text(text, encoding="utf-8")
            return subprocess.run([sys.executable, "cors-why.py", origin, str(path)], capture_output=True, text=True, cwd=Path(__file__).parent)

    def test_three(self):
        self.assertIn("wildcard, credentials not requested", self.ask("https://a.example", "Access-Control-Allow-Origin: *\n").stdout)
        blocked = self.ask("https://a.example", "Access-Control-Allow-Origin: *\nAccess-Control-Allow-Credentials: true\n")
        self.assertEqual(blocked.returncode, 1)
        self.assertIn("wildcard with", blocked.stdout)
        ok = self.ask("https://a.example", "Access-Control-Allow-Origin: https://a.example\n")
        self.assertEqual(ok.returncode, 0)

if __name__ == "__main__":
    unittest.main()
