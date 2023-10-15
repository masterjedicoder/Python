"""
Write pseudocode for a procedure that will calculate a^b 
without using an operator for exponents. The only operations you can use are 
addition, subtraction, multiplication, or division. Both a and b are positive integers.


Example (caluclating a * b without using multiplication):

product = 0
repeat b times:
    product = product + a
"""

def exponent(base,exp):
    if exp == 0:
        return 1
    if exp == 1:
        return base
    else:
        return base * exponent(base, exp - 1)

a = input("Write the base:")
b = input("Write the exponent:")

print(exponent(int(a), int(b)))