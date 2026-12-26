import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path


PILOT_DIR = Path(__file__).resolve().parents[1]
SCRIPT = PILOT_DIR / "cert_expiry_watch.py"
SPEC = importlib.util.spec_from_file_location("cert_expiry_watch", SCRIPT)
cert_expiry_watch = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = cert_expiry_watch
SPEC.loader.exec_module(cert_expiry_watch)


class CertExpiryWatchTest(unittest.TestCase):
    def write_inventory(self, payload):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "inventory.json"
        if isinstance(payload, str):
            path.write_text(payload, encoding="utf-8")
        else:
            path.write_text(json.dumps(payload), encoding="utf-8")
        return path

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            check=False,
            capture_output=True,
            text=True,
        )

    def test_build_findings_classifies_and_sorts(self):
        certificates = [
            cert_expiry_watch.Certificate("later.example", "Team B", date(2027, 1, 20)),
            cert_expiry_watch.Certificate("expired.example", "Team A", date(2026, 12, 20)),
            cert_expiry_watch.Certificate("ok.example", "Team C", date(2027, 6, 30)),
            cert_expiry_watch.Certificate("today.example", "Team A", date(2026, 12, 26)),
        ]

        findings, summary = cert_expiry_watch.build_findings(
            certificates, date(2026, 12, 26), 45
        )

        self.assertEqual([finding.name for finding in findings], [
            "expired.example",
            "today.example",
            "later.example",
        ])
        self.assertEqual(summary, {"total": 4, "expired": 1, "expiring": 2, "ok": 1})

    def test_cli_reports_findings_with_exit_code_1(self):
        path = self.write_inventory(
            {
                "certificates": [
                    {
                        "name": "api.example.internal",
                        "owner": "Platform Team",
                        "expires_on": "2027-01-15",
                    }
                ]
            }
        )

        result = self.run_cli(str(path), "--today", "2026-12-26", "--days", "45")

        self.assertEqual(result.returncode, 1)
        self.assertIn("EXPIRING: api.example.internal", result.stdout)
        self.assertEqual(result.stderr, "")

    def test_cli_no_findings_exits_0(self):
        path = self.write_inventory(
            [
                {
                    "name": "status.example.internal",
                    "owner": "Platform Team",
                    "expires_on": "2027-06-30",
                }
            ]
        )

        result = self.run_cli(str(path), "--today", "2026-12-26", "--days", "45")

        self.assertEqual(result.returncode, 0)
        self.assertIn("No expired or expiring certificates found.", result.stdout)

    def test_cli_json_output(self):
        path = self.write_inventory(
            [
                {
                    "name": "legacy.example.internal",
                    "owner": "Network Team",
                    "expires_on": "2026-12-20",
                }
            ]
        )

        result = self.run_cli(
            str(path), "--today", "2026-12-26", "--days", "45", "--format", "json"
        )

        self.assertEqual(result.returncode, 1)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["summary"]["expired"], 1)
        self.assertEqual(payload["findings"][0]["status"], "expired")
        self.assertEqual(payload["findings"][0]["days_remaining"], -6)

    def test_cli_invalid_json_exits_2_without_traceback(self):
        path = self.write_inventory("{not json")

        result = self.run_cli(str(path), "--today", "2026-12-26")

        self.assertEqual(result.returncode, 2)
        self.assertIn("Error: inventory is not valid JSON", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_cli_invalid_date_exits_2(self):
        path = self.write_inventory(
            [
                {
                    "name": "api.example.internal",
                    "owner": "Platform Team",
                    "expires_on": "15-01-2027",
                }
            ]
        )

        result = self.run_cli(str(path), "--today", "2026-12-26")

        self.assertEqual(result.returncode, 2)
        self.assertIn("expires_on must be a valid YYYY-MM-DD date", result.stderr)


if __name__ == "__main__":
    unittest.main()
