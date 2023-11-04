# IMPORT
import random

# INITALIZATION----------------------------------------------------------------

# Creates a boolean variable set to True
isRunning = True
# Initialize a list of adjectives
adjectives = ["Lil", "Big", "Fluffy", "Slim", "Crazy", "Silly", "Fabulous", "Squishy", "Evil", "Fuzzy", "Smooth", "Nosy", "Bitter", "Salty", "Mammoth", "Sweet", "Grumpy", "Modern", "Shivering", "Melted"]
# Initialize a list of endings
endings = ["asaurus", "the Great", "inator", "tastic", "zilla", "ster"]

# Define a function 'create_nickname'
def create_nickname(first_name, last_name, adjectives, endings):
    # Select a random adjective from the adjectives list
    adj = random.choice(adjectives)
    
    # Select a random ending from the endings list
    end = random.choice(endings)
    
    # Construct the nickname
    nickname = adj + " " + first_name + " " + last_name + end
    
    return nickname

if __name__ == "__main__":
    while isRunning:
        # Asks the user for their two names and stores in a variable
        first_name = input("Please enter your first name: ")
        last_name = input("Please enter your last name: ")
        # Calls the function and prints the result
        print(create_nickname(first_name, last_name, adjectives, endings))
        
        decision = input("Do you want to edit, contenue, or quit the game? (e/c/q): ")
        try:
            if decision.lower() == "e":
                pass
            if decision.lower() == "c":
                pass
            if decision.lower() == "q":
                print("Thank You For Playing!")
                quit()
        except Exception as e:
            print("Error: " + str(e))