# You can use the walrus operator := to assign values to variables as part of an expression.
# This can be useful to avoid repeating calculations or function calls.
# Walrus operators = assignment expressions
# Walrus Operator :=
# New to Python 3.8
"""
happy = True
print(happy)
"""

# print(happy=True)
print(happy := True)

"""
colors = list()
while True:
    color = input("Whats your fav Color? ")
    if color == 'quit':
        break
    colors.append(color)
"""

colors = list()
# while color := input("Whats your fav Color? ") and color != 'quit':
while color := input("Whats your fav Color? ") != "quit":
    colors.append(color)