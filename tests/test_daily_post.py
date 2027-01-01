import unittest
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scripts import generate_daily_post as daily


class DailyPostTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.posts = Path(directory.name) / "posts"
        override = patch.object(daily, "POSTS_PATH", self.posts)
        override.start()
        self.addCleanup(override.stop)

    def test_scheduled_run_uses_next_year_in_nepal(self):
        message = daily.main(datetime.fromisoformat("2026-12-31T20:43:00+00:00"))
        post = (self.posts / "2027-01-01.md").read_text(encoding="utf-8")
        self.assertIn("2027-01-01", post.splitlines()[0])
        self.assertTrue(post.endswith(f"> {message}\n"))

    def test_nepal_midnight_and_leap_day(self):
        daily.main(datetime.fromisoformat("2028-02-28T18:14:59+00:00"))
        daily.main(datetime.fromisoformat("2028-02-28T18:15:00+00:00"))
        self.assertEqual({p.stem for p in self.posts.iterdir()},
                         {"2028-02-28", "2028-02-29"})

    def test_late_retry_preserves_edited_post(self):
        daily.main(datetime.fromisoformat("2027-01-01T20:43:00+00:00"))
        post = self.posts / "2027-01-02.md"
        post.write_text("Edited", encoding="utf-8")
        daily.main(datetime.fromisoformat("2027-01-02T01:00:00+00:00"))
        self.assertEqual(list(self.posts.iterdir()), [post])
        self.assertEqual(post.read_text(encoding="utf-8"), "Edited")
