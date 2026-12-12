"""Run the synthetic example and check the assumptions behind both rates."""
from pathlib import Path
import sqlite3
import unittest

SQL = Path(__file__).with_name("first-fill.sql").read_text(encoding="utf-8")


class RateChecks(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript(SQL)

    def rates(self):
        return self.db.execute("SELECT filled, people, percent FROM rates").fetchall()

    def test_example(self):
        self.assertEqual(self.rates(), [(6, 10, 60.0), (6, 8, 75.0)])

    def test_same_day_and_day_30_are_inclusive(self):
        self.db.execute("DELETE FROM enrollments WHERE person NOT IN ('A','F')")
        self.assertEqual(self.rates(), [(2, 2, 100.0), (2, 2, 100.0)])

    def test_duplicate_and_later_fills_are_not_extra_people(self):
        self.db.execute("INSERT INTO fills VALUES ('A','2026-03-01'), ('A','2026-04-28')")
        self.assertEqual(self.rates(), [(6, 10, 60.0), (6, 8, 75.0)])

    def test_early_fill_in_recent_enrollment_only_changes_snapshot(self):
        self.db.execute("INSERT INTO fills VALUES ('I','2026-04-25')")
        self.assertEqual(self.rates(), [(7, 10, 70.0), (6, 8, 75.0)])

    def test_day_31_fill_is_too_late_for_cohort_measure(self):
        self.db.execute("INSERT INTO fills VALUES ('G','2026-04-18')")
        self.assertEqual(self.rates(), [(7, 10, 70.0), (6, 8, 75.0)])

    def test_out_of_scope_events(self):
        self.db.execute("INSERT INTO fills VALUES ('G','2026-03-17'), ('H','2026-05-01')")
        self.db.execute("INSERT INTO enrollments VALUES ('K','2026-05-01')")
        self.assertEqual(self.rates(), [(6, 10, 60.0), (6, 8, 75.0)])

    def test_empty_cohort_has_no_rate(self):
        self.db.execute("UPDATE config SET as_of='2026-03-01'")
        self.assertEqual(self.rates(), [(1, 1, 100.0), (0, 0, None)])

    def test_after_everyone_has_had_30_days(self):
        self.db.execute("UPDATE config SET as_of='2026-05-25'")
        self.assertEqual(self.rates(), [(6, 10, 60.0), (6, 10, 60.0)])


if __name__ == "__main__":
    with sqlite3.connect(":memory:") as db:
        db.executescript(SQL)
        for metric, filled, people, percent in db.execute("SELECT * FROM rates"):
            print(f"{metric:<20} {filled}/{people}   {percent}%")
    db.close()
    unittest.main(verbosity=2)
