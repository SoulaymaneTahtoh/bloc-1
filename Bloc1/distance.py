import math
x1 = float(input("donner la valeur x1 : "))
y1 = float(input("donner la valeur y1 : "))
x2 = float(input("donner la valeur x2 : "))
y2 = float(input("donner la valeur y2 : "))
distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(f"D: {distance:.2f}")
