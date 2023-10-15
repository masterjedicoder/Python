print("Please pick a number from 1 to 100")
print("To aswer please choose, 'Higher', 'Lower', or 'Correct' ")

num = str(input("Is the number '50'? "))

if num == 'Higher':
    num = str(input("Is the number '50'? "))
elif num == 'Lower':
    num = str(input("Is the number '50'? "))
elif num == 'Correct':
    print("Thank You for playing")
else:
    print("Sorry, Try again")