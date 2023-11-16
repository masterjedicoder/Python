# INITIALIZATION
RANGE = 100

def is_divisible(x, y):
    return x % y == 0

for num in range(1, RANGE+1):
    if is_divisible(num, 3):
        print("Fizz")
    elif is_divisible(num, 8):
        print("Buzz")
    if is_divisible(num, 3) and is_divisible(num, 8):
        print("FizzBuzz")
    elif not is_divisible(num, 3) and not is_divisible(num, 8):
        print(num)