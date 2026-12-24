import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path

from baha.readme_stats import START, END, LEGACY, TAIPEI, render, update_readme


class PersonalStatsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.readme = self.root / "README.md"
        self.ledger = self.root / "signin-state.json"
        self.original = f"前文\n{START}\n{LEGACY}\n{END}\n後文\n"
        self.readme.write_text(self.original, encoding="utf-8")
        self.now = datetime.fromisoformat("2026-12-24T12:00:00+08:00")

    def put(self, days):
        self.ledger.write_text(json.dumps({"blocked": False, "days": days}), encoding="utf-8")

    def test_verified_distinct_dates_and_streak(self):
        self.put({
            "2026-12-20": {"status": "signed", "time": "2026-12-20T08:00:00+08:00"},
            "2026-12-21": {"status": "blocked", "reason": "PRIVATE"},
            "2026-12-22": {"status": "already_signed", "time": "2026-12-22T08:00:00+08:00"},
            "2026-12-23": {"status": "signed", "time": "2026-12-23T08:00:00+08:00"},
            "2026-12-24": {"status": "signed", "time": "2026-12-23T20:00:00Z", "reason": "PRIVATE"},
        })
        self.assertTrue(update_readme(self.readme, self.ledger, self.now))
        out = self.readme.read_text()
        self.assertIn("| **3 天** | **4 天** | **3 天** |", out)
        self.assertIn("2026/12/24 04:00", out)
        self.assertIn("今日已驗證", out)
        self.assertNotIn("PRIVATE", out)
        self.assertNotIn("signin-stats.svg", out)
        self.assertTrue(out.startswith("前文\n" + START))
        self.assertTrue(out.endswith(END + "\n後文\n"))
        self.assertFalse(update_readme(self.readme, self.ledger, self.now))

    def test_empty_missing_malformed_and_duplicate(self):
        self.assertIn("尚未建立", render(self.ledger, self.now))
        self.put({})
        self.assertIn("尚無已驗證", render(self.ledger, self.now))
        self.ledger.write_text('{"blocked":false,"days":{"2026-12-24":{},"2026-12-24":{}}}')
        self.assertIn("暫不顯示", render(self.ledger, self.now))
        self.ledger.write_text("{")
        self.assertIn("暫不顯示", render(self.ledger, self.now))

    def test_stale_and_mismatched_timestamp(self):
        self.put({"2026-12-20":{"status":"signed","time":"2026-12-20T08:00:00+08:00"}})
        self.assertIn("超過 48 小時", render(self.ledger, self.now))
        self.put({"2026-12-24":{"status":"signed","time":"2026-12-23T08:00:00+08:00"}})
        self.assertIn("暫不顯示", render(self.ledger, self.now))

    def test_legacy_and_ambiguous_markers(self):
        self.readme.write_text("before\n" + LEGACY + "\nafter", encoding="utf-8")
        self.assertTrue(update_readme(self.readme, self.ledger, self.now))
        text = self.readme.read_text()
        self.assertTrue(text.startswith("before\n" + START))
        self.assertTrue(text.endswith(END + "\nafter"))
        self.readme.write_text(START + START + END)
        with self.assertRaises(ValueError):
            update_readme(self.readme, self.ledger, self.now)
        self.assertEqual(self.readme.read_text(), START + START + END)

    def test_actual_cli_private_and_public_guards(self):
        repo = Path(__file__).resolve().parents[1]
        env = dict(os.environ, PYTHONPATH=str(repo), README_STATS_PRIVATE="false",
                   GITHUB_REF="refs/heads/main", GITHUB_REPOSITORY="sample/private")
        def run():
            return subprocess.run([sys.executable, "-B", "-m", "baha.readme_stats"], cwd=self.root, env=env, capture_output=True, text=True)
        self.assertEqual(run().returncode, 0)
        self.assertEqual(self.readme.read_text(), self.original)
        env["README_STATS_PRIVATE"] = "true"
        env["GITHUB_REF"] = "refs/heads/feature"
        self.assertEqual(run().returncode, 0)
        self.assertEqual(self.readme.read_text(), self.original)
        env["GITHUB_REF"] = "refs/heads/main"
        env["GITHUB_REPOSITORY"] = "Enas31-tech/Bahamut-Auto-Sign-V2.2"
        self.assertEqual(run().returncode, 0)
        self.assertEqual(self.readme.read_text(), self.original)
        env["GITHUB_REPOSITORY"] = "sample/private"
        today = datetime.now(TAIPEI).replace(microsecond=0)
        self.put({today.date().isoformat(): {"status": "already_signed", "time": today.isoformat()}})
        self.assertEqual(run().returncode, 0)
        out = self.readme.read_text()
        self.assertIn("| **0 天** | **1 天** | **1 天** |", out)
        self.assertNotIn("signin-stats.svg", out)
        self.assertEqual(run().returncode, 0)
        self.assertEqual(self.readme.read_text(), out)
