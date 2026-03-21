import math
from circle import Circle

def test_perimeter():
    c = Circle(5)
    assert c.perimeter() == 2 * math.pi * 5

def test_perimeter_zero():
    c = Circle(0)
    assert c.perimeter() == 0

def test_area():
    c = Circle(5)
    assert c.area() == math.pi * 25

def test_area_zero():
    c = Circle(0)
    assert c.area() == 0