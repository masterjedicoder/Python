import random

# This function converts regular text to bold unicode characters
def bold(text):
    result = ''
    for c in text:
        if 'A' <= c <= 'Z':
            result += chr(0x1D400 + ord(c) - ord('A'))
        elif 'a' <= c <= 'z':
            result += chr(0x1D434 + ord(c) - ord('a'))
        else:
            result += c
    return result

# Center alignment for the title
CENTER = 62

# Dictionary to store the final order and their quantities
final_order = {}

# List of foods and their prices
foods = {
    'cake': 3.48,
    'brownies': 1.52,
    'oranges': 4.97,
    'rice': 1.00,
    'mystery-special': random.uniform(1.564648584574975, 124541134.51576916458971692345256647297836258362984736235)
}

# The Black Market
secret_menu = {
    'golden-egg': 999.99
}

# This function prints the title and calls the function to take the user's order.
def getTitle():
    # Print the title in bold, capitalize each word, and center it.
    print(bold("Greetings!, Welcome to foods inc.").title().center(CENTER))
    # Print a line of dashes for visual separation.
    print('-'.center(CENTER, '-'))
    # Call the function to take the user's order.
    takeOrder()

# This function takes the user's order.
def takeOrder():
    total_cost = 0
    while True:
        # Print the list of available foods.
        print(f"We have-{list(foods.keys())}")
        # Ask the user what they would like to order.
        print(f"What would you like to order?\nYou can type {bold('done')} when your finished.")
        # Take the user's order.
        your_order = input("Your Order? ")
        # If the user is done ordering, break the loop.
        if your_order.lower() == "done":
            print(f"You Ordered {final_order}")
            getTotalCost(total_cost)
            break
        # If the user says 'secret', reveal the secret menu.
        elif your_order.lower() == "secret":
            print("Welcome to the blackmarket")
            print("You've unlocked the secret menu!")
            foods.update(secret_menu)
        # If the user orders something not in the list, print a message and continue the loop.
        elif your_order.lower() not in [food.lower() for food in foods.keys()]:
            print()
            print("Sorry about that, we don't have your order.")
            print()
        # If the user orders something in the list, add the cost to the total and print a confirmation message.
        else:
            total_cost += foods[your_order.lower()]
            print(f"You Ordered {your_order.title()}")
            # Add the ordered item to the final_order dictionary and increment its count
            final_order[your_order.title()] = final_order.get(your_order.title(), 0) + 1
            print()

# This function prints the total cost.
def getTotalCost(total_cost):
    print(f"Your total cost is ${'{:,.2f}'.format(total_cost)}")
    print(f"Thanks for shopping with {bold('Foods Inc.'.upper())}")

# Main Function calls Everything needed to be ran
def main():
    getTitle()

if __name__ == '__main__':
    main()
