import math

def triangle_perimeter(a, b, c):
    return a + b + c

def circle_perimeter(r):
    return 2 * math.pi * r

def square_perimeter(a):
    return 4 * a

def rectangle_perimeter(l, w):
    return 2 * (l + w)

def parallelogram_perimeter(a, b):
    return 2 * (a + b)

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

isRunning = True

if __name__ == '__main__':
    while isRunning:
        shape = input("Which shape would you like to calculate the perimeter of? \n ['triangle', 'circle', 'square', 'rectangle', 'parallelogram', 'trapezoid'] : ")
        if shape not in shapes:
            print(f"Cannot compute perimeter of shape: {shape}")
        else:
            sides = list(map(float, input("Enter the lengths of the sides separated by spaces: ").split()))
            try:
                print(f"The perimeter is {shapes[shape](*sides)}.")
            except TypeError:
                print("Invalid number of sides provided for the chosen shape.")
        end = input("Do you want to continue? (y/n): ")
        if end.lower() == 'n':
            print("Thank You for Trying")
            isRunning = False
        else:
            None