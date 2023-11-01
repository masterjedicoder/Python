import math

def triangle_perimeter(a, b, c):
    return a + b + c

def circle_perimeter(r):
    return 2 * math.pi * r

def square_perimeter(a):
    return 4 * a

def rectangle_perimeter(l, w):
    return 2(l, w)

def parallelogram_perimeter(a, b):
    return 2(a + b)

def trapezoid_perimeter(a, b, c, d):
    return a + b + c + d

shapes = {
    'triangle': triangle_perimeter,
    'circle': circle_perimeter,
    'square': square_perimeter,
    'rectangle': rectangle_perimeter,
    'parallelogram': parallelogram_perimeter,
    'trapezoid': trapezoid_perimeter
}

