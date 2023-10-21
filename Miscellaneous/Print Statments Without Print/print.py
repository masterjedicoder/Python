import sys

# You could just use but it doesent have the automatic linebreak as print
sys.stdout.write("Hello, world")
sys.stdout.write("Welcome")
print("Greetings")
# You can also use the end parameter of the print function to change the ending character
print("Greetings", end=".")

# so I wrote this function here instead though if I had more time then I would write a class instead
    # The *args parameter means that you can pass one or more arguments to the function
    # The sep parameter is used to specify the separator between the arguments
    # The end parameter is used to specify what to print at the end of the output
def printer(*args, sep=" ", end="\n"):
    # This loops through each argument and its index
    for i, arg in enumerate(args):
        # This converts the argument to a string and writes it to the standard output stream(stdout)
        sys.stdout.write(str(arg))
        # If this is not the last argument, write the separator to the standard output stream(stdout)
        if i < len(args) - 1:
            sys.stdout.write(sep)
    # Write the ending character to the standard output stream(stdouy)
    sys.stdout.write(end)
    # Flushes the output buffer to ensure that the output is displayed immediately
    sys.stdout.flush()


printer("Hello", "world") # Prints "Hello world\n"
printer(1, 2, 3) # Prints "1 2 3\n"
printer(1, 2, 3, sep=", ") # Prints "1, 2, 3\n"
printer("This is a test", end=".") # Prints "This is a test."
printer("Yo") # Prints "Yo\n"
printer("Sup") # Prints "Sup\n"

a = "Greetings mortal"
printer(a) # Prints "Greetings mortal"
print(f"Hello, {a} how are you??")
