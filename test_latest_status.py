import unittest
from datetime import datetime

from latest_status import ScanEvent, latest_status


def at(hhmm):
    return datetime.fromisoformat(f"2026-12-10T{hhmm}")


EXAMPLE = [
    ScanEvent("e1", "S1", "picked_up", at("09:00")),
    ScanEvent("e2", "S1", "in_transit", at("11:00")),
    ScanEvent("e2", "S1", "in_transit", at("11:00")),
    ScanEvent("e3", "S2", "picked_up", at("10:00")),
    ScanEvent("e4", "S1", "delivered", at("15:00")),
]


class LatestStatusTest(unittest.TestCase):
    def test_example_input(self):
        self.assertEqual(latest_status(EXAMPLE), {"S1": "delivered", "S2": "picked_up"})

    def test_same_result_when_events_arrive_in_reverse(self):
        self.assertEqual(latest_status(list(reversed(EXAMPLE))), {"S1": "delivered", "S2": "picked_up"})

    def test_same_timestamp_picks_further_status(self):
        events = [ScanEvent("a", "S3", "delivered", at("12:00")), ScanEvent("b", "S3", "in_transit", at("12:00"))]
        self.assertEqual(latest_status(events), {"S3": "delivered"})

    def test_empty_input(self):
        self.assertEqual(latest_status([]), {})


if __name__ == "__main__":
    unittest.main()
