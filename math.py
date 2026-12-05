import math

angle = float(input("enter the angle in degrees: "))

radian = math.radians(angle)

sin_value = math.sin(radian)
cos_value = math.cos(radian)
tan_value = math.tan(radian)

print("sin value is", sin_value)
print("cos value is", cos_value)
print("tan value is", tan_value)