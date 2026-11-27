import math

def f(height):
    d = 3.57 * math.sqrt(height)
    return round(d,2)

print(f(20))