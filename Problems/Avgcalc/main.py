"""
Initialize variables for sum, min, max, and avg
For i from 1 to 5
     Read number
     Add number to sum
     If number is less than min, update min
     If number is greater than max, update max
Calculate avg as sum divided by 5
Print "The average is ", avg
Print "The minimum number is ", min
Print "The maximum number is ", max
"""
# Initialize variables
numbers = []
sum = 0

# Read in five numbers
for i in range(5):
    number = float(input("Enter a number: "))
    numbers.append(number)
    sum += number

# Calculate average
avg = sum / 5

# Find min and max
min_num = min(numbers)
max_num = max(numbers)

# Print results
print("The average is ", avg)
print("The minimum number is ", min_num)
print("The maximum number is ", max_num)
