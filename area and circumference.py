# Experiment 2: Circle calculations
import math
radius = float(input("Enter the radius of circle: "))

area = math.pi*radius**2
circumference = 2* math.pi*radius 
area_integer = int(area)
print(f"Area          : {area:.2f}")
print(f"circumference : {circumference:.2f}")
print(f"Area as int   : {area_integer}")