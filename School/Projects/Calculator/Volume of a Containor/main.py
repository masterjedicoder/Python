from math import pi # Imports the math library for pi

# Calculates the cone volume
def cone_volume(r, h):
    return (pi * (r**2) * (h / 3))

# Calculates the sphere volume
def sphere_volume(r):
    return ((4/3) * pi * (r**3))

# Calculates the cube volume
def cube_volume(a):
    return (a**3)

# Calculates the rectangular_prism volume
def rectangular_prism_volume(l, w, h):
    return (l * w * h)

# Calculates the pyramid volume
def pyramid_volume(l, w, h):
    return ((l*w*h)/3)

# Calculates the cylinder volume
def cylinder_volume(r, h):
    return (pi * (r**2) * h)

# A Dictionary mapping shape names to their corresponding volume functions
shapes = {
    'cone': cone_volume,
    'sphere': sphere_volume,
    'cube': cube_volume,
    'rectangular prism': rectangular_prism_volume,
    'pyramid': pyramid_volume,
    'cylinder': cylinder_volume
}

# Sets running to True
isRunning = True

# Runs the main code
if __name__ == '__main__':
    # While running is true the code runs
    while isRunning:
        sides = []
        # Asks the shape to be calcuated
        shape = input("Which shape would you like to calculate the volume of? \n ['cone', 'sphere', 'cube', 'rectangular_prism', 'pyramid', 'cylinder'] : ")

        # Checks if input is in the Shapes dictionary and if it isn't runs this code
        if shape not in shapes:
            print(f"Cannot compute volume of shape: {shape}")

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
            
            # Runs if input is a cone
            if shape.lower() == 'cone':
                # Asks an input, stores as a list and a float, splits it by the space and maps it to a list
                sides = list(map(float, input("Please enter the radius and height of the cone, separated by a space: ").split()))

            # Runs if input is a sphere
            elif shape.lower() == 'sphere':
                # Asks an input, stores as a list and a float, splits it by the space and maps it to a list
                sides = [float(input("Please enter the radius of the sphere: "))]

            # Runs if input is a cube
            elif shape.lower() == 'cube':
                # Asks an input, stores as a list and a float, splits it by the space and maps it to a list
                sides = [float(input("Please enter the length of one side of the cube: "))]

            # Runs if input is a rectangular_prism
            elif shape.lower() == 'rectangular prism':
                # Asks an input, stores as a list and a float, splits it by the space and maps it to a list
                sides = list(map(float, input("Please enter the length, width, and height of the rectangular prism, separated by a space: ").split()))

            # Runs if input is a pyramid
            elif shape.lower() == 'pyramid':
                # Asks an input, stores as a list and a float, splits it by the space and maps it to a list
                sides = list(map(float, input("Please enter the length, width, and height of the pyramid, separated by a space: ").split()))

            # Runs if input is a cylinder
            elif shape.lower() == 'cylinder':
                # Asks an input, stores as a list and a float, splits it by the space and maps it to a list
                sides = list(map(float, input("Please enter the radius and height of the cylinder, separated by a space: ").split()))

            # After storing the sides or radius
            # Tries to print the volume of the shape
            try:
                # Check if all inputs are positive
                if any(side <= 0 for side in sides):
                    print("Invalid input. Side lengths and radii must be positive.")
                else:
                    print(f"The volume is {shapes[shape](*sides)}.")
            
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