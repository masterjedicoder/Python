p = int(input("How many PENNIES do you have?"))
n = int(input("How many NICKELS do you have?"))
d = int(input("How many DIMES do you have?"))
q = int(input("How many QUARTERS do you have?"))
one = int(input("How many $1 BILLS do you have?"))
five = int(input("How many $5 BILLS do you have?"))
ten = int(input("How many $10 BILLS do you have?"))
twenty = int(input("How many $20 BILLS do you have?"))
fifty = int(input("How many $50 BILLS do you have?"))
hundred = int(input("How many $100 BILLS do you have?"))

p = p * 0.01
n = n * 0.05
d = d * 0.10
q = q * 0.25
one = one * 1.00
five = five * 5.00
ten = ten * 10.00
twenty = twenty * 20.00
fifty = fifty * 50.00
hundred = hundred * 100.00

total = str(round(p + n + d + q + one + five + ten + twenty + fifty + hundred, 2))

print("$"+total)