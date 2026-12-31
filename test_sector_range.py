import math
import unittest

from sector import sector_area


class SectorRangeTests(unittest.TestCase):
    def test_reference_angles(self):
        for degrees in (0, 90, 120, 270, 360):
            with self.subTest(degrees=degrees):
                self.assertAlmostEqual(sector_area(10, degrees),
                                       math.radians(degrees) * 50)

    def test_smallest_angle_can_have_a_normal_area(self):
        # 2**-1074 times (2**537)**2 is exactly one.
        angle = math.ldexp(1.0, -1074)
        radius = math.ldexp(1.0, 537)
        self.assertTrue(math.isclose(sector_area(radius, angle),
                                     math.pi / 360, rel_tol=1e-15))

    def test_extremes_keep_the_ui_range_signals(self):
        self.assertEqual(sector_area(1e308, 0), 0)
        self.assertEqual(sector_area(1e308, 360), math.inf)
        self.assertEqual(sector_area(1e-308, 360), 0)


if __name__ == '__main__':
    unittest.main()
