import math
import pytest
from circle import Circle

def test_perimeter():
    c = Circle(radius=5)
    assert c.perimeter() == pytest.approx(2 * math.pi * 5)

def test_area():
    c = Circle(radius=5)
    assert c.area() == pytest.approx(math.pi * 25)

def test_perimeter_zero():
    c = Circle(radius=0)
    assert c.perimeter() == 0

def test_area_zero():
    c = Circle(radius=0)
    assert c.area() == 0
