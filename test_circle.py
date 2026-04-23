import unittest
import math
from circle import Circle


class TestCircle(unittest.TestCase):

    def test_perimeter_radius_one(self):
        c = Circle(1)
        self.assertAlmostEqual(c.perimeter(), 2 * math.pi, places=4)

    def test_perimeter_radius_five(self):
        c = Circle(5)
        self.assertAlmostEqual(c.perimeter(), 2 * math.pi * 5, places=4)

    def test_area_radius_one(self):
        c = Circle(1)
        self.assertAlmostEqual(c.area(), math.pi, places=4)

    def test_area_radius_five(self):
        c = Circle(5)
        self.assertAlmostEqual(c.area(), math.pi * 25, places=4)

    def test_zero_radius(self):
        c = Circle(0)
        self.assertAlmostEqual(c.perimeter(), 0, places=4)
        self.assertAlmostEqual(c.area(), 0, places=4)


if __name__ == '__main__':
    unittest.main()
