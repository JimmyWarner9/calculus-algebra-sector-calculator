import math
import unittest

from sector import sector_percent


class SectorPercentTests(unittest.TestCase):
    def test_endpoints_and_quarter(self):
        self.assertEqual(sector_percent(0), "0.00%")
        self.assertEqual(sector_percent(90), "25.00%")
        self.assertEqual(sector_percent(360), "100.00%")

    def test_partial_sectors_never_look_empty_or_full(self):
        for angle in (0.001, math.nextafter(0, 1)):
            self.assertEqual(sector_percent(angle), "<0.01%")
        for angle in (359.999, math.nextafter(360, 0)):
            self.assertEqual(sector_percent(angle), ">99.99%")
