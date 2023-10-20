import sys

def printer(*args, sep=" ", end="\n"):
    for i, arg in enumerate(args):
        sys.stdout.write(str(arg))
        if i < len(args) - 1:
            sys.stdout.write(sep)
    sys.stdout.write(end)
    sys.stdout.flush()


printer("Hello", "world")
printer(1, 2, 3, sep=", ")
printer("This is a test", end=".")
printer("Yo")
printer("Sup")