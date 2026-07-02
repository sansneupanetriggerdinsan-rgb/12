import math

def circumference(radius):
    return 2*math.pi* radius

r= float(input("enter the radius of the circle:"))
print ('circumference of the circle=', circumference(r))