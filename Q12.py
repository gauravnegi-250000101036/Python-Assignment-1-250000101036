# Assignment No. 1
# Question No. 12
# Python Programming Assignment

# Calculate the area and circumference of a circle
import math

radius = float(input("Enter radius: "))
area = math.pi * radius ** 2
circumference = 2 * math.pi * radius

print("Area =", round(area, 2))
print("Circumference =", round(circumference, 2))
