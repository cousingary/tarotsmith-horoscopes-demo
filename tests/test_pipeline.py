import unittest

from src.chart_parser import load_weeks, parse_position
from src.pipeline import SIGNS, build_all_briefs, run_week
from src.transit_engine import decan_card, find_aspects, lunar_phase

CSV = "data/weekly_snapshot_example.csv"


class PipelineTest(unittest.TestCase):
    def test_parse_position(self):
        pos = parse_position("Pisces 21°10' Rx")
        self.assertEqual((pos["sign"], pos["abs_deg"], pos["retrograde"]), ("Pisces", 351.1667, True))
        self.assertIsNone(parse_position("Nowhere 1°00'"))

    def test_aspect_across_zero_aries(self):
        a = find_aspects({"Sun": {"abs_deg": 359.0}, "Moon": {"abs_deg": 1.0}})
        self.assertEqual((a[0]["aspect"], a[0]["orb"]), ("conjunction", 2.0))

    def test_phase_and_decan(self):
        self.assertEqual(lunar_phase(350, 170)["phase"], "Full Moon")
        self.assertEqual(decan_card(0), "Two of Wands")
        self.assertEqual(decan_card(359.9), "Ten of Cups")

    def test_example_week_builds_24_briefs(self):
        week = load_weeks(CSV)[0]
        self.assertEqual(len(week["transits"]), 13)
        briefs = build_all_briefs(week)
        for kind in ("sun_batches", "rising_batches"):
            self.assertEqual([b["sign"] for batch in briefs[kind] for b in batch], SIGNS)
        pisces_rising = briefs["rising_batches"][-1][-1]
        self.assertEqual(pisces_rising["house_placements"]["Sun"]["house"], 1)

    def test_writer_stays_private(self):
        with self.assertRaises(NotImplementedError):
            run_week("2026-03-02", CSV)


if __name__ == "__main__":
    unittest.main()
