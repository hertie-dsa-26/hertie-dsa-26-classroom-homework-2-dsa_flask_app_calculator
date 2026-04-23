import numpy as np #import for pi

class Circle:                               #makes class 
    def __init__(self, radius):             #creates method that takes radius as input
        self.radius = radius
    def perimeter(self):                    #takes radius and returns perimeter
        return 2*np.pi* self.radius 
    def area(self):                         #returns area
        return np.pi* self.radius**2
    




