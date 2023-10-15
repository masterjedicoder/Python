"""
Please enter an integer: 20
The integer you have inputted is: 20
Its prime factorization is:  [2, 2, 5]

Please enter an integer: 2
The integer you inputted is: 2
The number is prime
"""
import math
import sys

num = int(input("Please enter an integer: "))
n = 2
y = 0
print("The integer you have inputted is:", num)



if num <= 1:
    print(f"{num} is not a prime number.")
else:
    for x in range(2, num):
        if num % x == 0:
            y = 1 
if y != 1:
    print(f"{num} is a prime number.")
    sys.exit()

print("Its prime factorization is: ", end="")

while num != 1:
    if num % n == 0:
        num = num / n
        print(n, end=", ")
        
    else:
        n = n + 1


"""
if int is prime:
    print("The number is prime")
elif int is not prime:
    do math
    print("Its prime factorization is: " factors)
else:
    print("The number you have selected does not fit the requirements")
"""