import math # Imports the math library for pi

# Calculates the triangle perimeter
def triangle_perimeter(a, b, c):
    return a + b + c

# Calculates the circle perimeter
def circle_perimeter(r):
    return 2 * math.pi * r

# Calculates the square perimeter
def square_perimeter(a):
    return 4 * a

# Calculates the rectangle perimeter
def rectangle_perimeter(l, w):
    return 2 * (l + w)

# Calculates the parallelogram perimeter
def parallelogram_perimeter(a, b):
    return 2 * (a + b)

# Calculates the trapezoid perimeter
def trapezoid_perimeter(a, b, c, d):
    return a + b + c + d

# A Dictionary mapping shape names to their corresponding perimeter functions
shapes = {
    'triangle': triangle_perimeter,
    'circle': circle_perimeter,
    'square': square_perimeter,
    'rectangle': rectangle_perimeter,
    'parallelogram': parallelogram_perimeter,
    'trapezoid': trapezoid_perimeter
}

# Sets running to True
isRunning = True

# Runs the main code
if __name__ == '__main__':
    # While running is true the code runs
    while isRunning:
        # Asks the shape to be calcuated
        shape = input("Which shape would you like to calculate the perimeter of? \n ['triangle', 'circle', 'square', 'rectangle', 'parallelogram', 'trapezoid'] : ")

        # Checks if input is in the Shapes dictionary and if it isn't runs this code
        if shape not in shapes:
            print(f"Cannot compute perimeter of shape: {shape}")

        # If it is in the dictionary then runs
        else:
            # input("...")
            # This line takes input from the user. The user is expected to enter numbers separated by spaces.

            # .split()
            # This method splits the input string into a list where each word becomes a separate item in the list.

            # map(float, ...)
            # This applies the float function to each item in the list, converting each item (which is a string) into a float.

            # list(...)
            # Finally, this converts the map objects into a list.
            
            # Runs if input is a triangle
            if shape.lower() == 'triangle':
                # Asks an input, stores as a list and a float, splits it by the space and maps it to a list
                sides = list(map(float, input("Enter the lengths of the sides separated by spaces (3): ").split()))

            # Runs if input is a circle
            elif shape.lower() == 'circle':
                # Asks an input, stores as a list and a float, splits it by the space and maps it to a list
                sides = list(map(float, input("Enter the length of the radius (1): ").split()))

            # Runs if input is a square
            elif shape.lower() == 'square':
                # Asks an input, stores as a list and a float, splits it by the space and maps it to a list
                sides = list(map(float, input("Enter the length of the side (1): ").split()))

            # Runs if input is a rectangle
            elif shape.lower() == 'rectangle':
                # Asks an input, stores as a list and a float, splits it by the space and maps it to a list
                sides = list(map(float, input("Enter the length and width in their respective order (2): ").split()))

            # Runs if input is a parallelogram
            elif shape.lower() == 'parallelogram':
                # Asks an input, stores as a list and a float, splits it by the space and maps it to a list
                sides = list(map(float, input("Enter the lengths of the base and the side separated by spaces (2): ").split()))

            # Runs if input is a trapezoid
            elif shape.lower() == 'trapezoid':
                # Asks an input, stores as a list and a float, splits it by the space and maps it to a list
                sides = list(map(float, input("Enter the lengths separated by spaces (4): ").split()))

            # It will never reach here
            else:
                None

            # After storing the sides or radius
            # Tries to print the perimeter of the shape
            try:
                # Check if all inputs are positive
                if any(side <= 0 for side in sides):
                    print("Invalid input. Side lengths and radii must be positive.")
                else:
                    print(f"The perimeter is {shapes[shape](*sides)}.")
            
            # Checks for an error and prints
            except ValueError:
                print("Invalid input. Please enter numbers only.")
            except TypeError:
                print("Invalid number of sides provided for the chosen shape.")
            except Exception as e:
                print(f"An unexpected error occurred: {str(e)}")

        # Asks if user wants to continue
        end = input("Do you want to continue? (y/n): ")
        # If no then terminates the program
        if end.lower() == 'n':
            print("Thank You for Trying")
            isRunning = False
        # If yes or anything else then continues the program
        else:
            None