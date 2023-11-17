#------------------------------------------------------------------------------------------------------------------------

# This function prints the title of the game
def title():
    print("Welcome to the Adventure of YOU".center(62))
    print("You have a big test at school today. Choose your path wisely!".center(62))

#------------------------------------------------------------------------------------------------------------------------

# This function gets the user's choice from the given options
def get_choice(options):
    choice = input("Enter the number of your choice: ")
    if choice in options:
        return choice
    else:
        print("Invalid input. Please try again.")
        return get_choice(options)

#------------------------------------------------------------------------------------------------------------------------

# This function starts the game and asks the user to choose a path
def start():
    print("\nYou are going to school. You see three paths.\nOne is a shortcut through the woods (path 1),\nthe other is the usual way by the road (path 2),\nand the last one is a secret tunnel (path 3).\nWhich path do you choose?")
    choice = get_choice(["1", "2", "3"])
    if choice == "1":
        woods_path()
    elif choice == "2":
        road_path()
    elif choice == "3":
        tunnel_path()

#------------------------------------------------------------------------------------------------------------------------

# This function is called when the user chooses the woods path
def woods_path():
    print("\nYou are in the woods.\nSuddenly, you see a bear (path 1),\nA fox (path 2),\nAnd a rabbit (path 3).\nWhich one do you follow?")
    choice = get_choice(["1", "2", "3"])
    if choice == "1":
        bear_path()
    elif choice == "2":
        fox_path()
    elif choice == "3":
        rabbit_path()

# This function is called when the user chooses to follow the bear
def bear_path():
    print("\nYou followed the bear and found a hidden treasure!\nDo you take it (path 1) or leave it (path 2)?")
    choice = get_choice(["1", "2"])
    if choice == "1":
        print("You took the treasure and became rich. Congratulations, you won!\nWho knew following a bear could lead to such fortune!")
    elif choice == "2":
        print("You left the treasure and continued to school. You reached on time but missed a great opportunity. Game over.\nSometimes, taking risks can lead to great rewards!")

# This function is called when the user chooses to follow the fox
def fox_path():
    print("\nYou followed the fox and found a secret path to school!\nDo you take it (path 1) or continue in the woods (path 2)?")
    choice = get_choice(["1", "2"])
    if choice == "1":
        print("You took the secret path and reached school early. Congratulations, you won!\nWho knew following a fox could lead to such a shortcut!")
    elif choice == "2":
        print("You continued in the woods and got lost. You're late for school. Game over.\nNext time, be careful who you follow!")

# This function is called when the user chooses to follow the rabbit
def rabbit_path():
    print("\nYou followed the rabbit and fell into a hole!\nDo you climb out (path 1) or explore the hole (path 2)?")
    choice = get_choice(["1", "2"])
    if choice == "1":
        print("You climbed out of the hole and continued to school. You reached on time but missed an adventure. Game over.\nSometimes, exploring can lead to great adventures!")
    elif choice == "2":
        print("You explored the hole and found a secret underground city. Congratulations, you won!\nWho knew following a rabbit could lead to such a discovery!")

#------------------------------------------------------------------------------------------------------------------------

# This function is called when the user chooses the road path
def road_path():
    print("\nYou are on the road.\nYou see a bike (path 1),\nA skateboard (path 2),\nAnd a scooter (path 3).\nWhich one do you choose to ride to school?")
    choice = get_choice(["1", "2", "3"])
    if choice == "1":
        bike_path()
    elif choice == "2":
        skateboard_path()
    elif choice == "3":
        scooter_path()
        

# This function is called when the user chooses to ride the bike
def bike_path():
    print("\nYou chose the bike and started pedaling fast!\nDo you take the scenic route (path 1) or the direct route (path 2)?")
    choice = get_choice(["1", "2"])
    if choice == "1":
        print("You took the scenic route and enjoyed a beautiful ride. You arrived at school refreshed and ready for the day. Congratulations, you won!\nWho knew a bike ride could be so invigorating!")
    elif choice == "2":
        print("You took the direct route and got to school super early. You had time to review and aced the test. Congratulations, you won!\nWho knew a bike could give you such an advantage!")

# This function is called when the user chooses to ride the skateboard
def skateboard_path():
    print("\nYou chose the skateboard and started cruising!\nDo you do a trick on the way (path 1) or ride smoothly (path 2)?")
    choice = get_choice(["1", "2"])
    if choice == "1":
        print("You did a trick and everyone was impressed. You became the coolest kid in school. Congratulations, you won!\nWho knew a skateboard trick could make you so popular!")
    elif choice == "2":
        print("You rode smoothly and got to school safely. You were calm and focused for the test. Congratulations, you won!\nWho knew a smooth skateboard ride could lead to such tranquility!")

# This function is called when the user chooses to ride the scooter
def scooter_path():
    print("\nYou chose the scooter and started scooting!\nDo you take the bumpy path (path 1) or the smooth path (path 2)?")
    choice = get_choice(["1", "2"])
    if choice == "1":
        print("You took the bumpy path and had an exciting ride. You arrived at school full of energy and aced the test. Congratulations, you won!\nWho knew a bumpy scooter ride could be so energizing!")
    elif choice == "2":
        print("You took the smooth path and had a peaceful ride. You arrived at school relaxed and did great on the test. Congratulations, you won!\nWho knew a smooth scooter ride could lead to such serenity!")


#------------------------------------------------------------------------------------------------------------------------

# This function is called when the user chooses the tunnel path
def tunnel_path():
    print("\nYou are in the tunnel.\nYou see a light at the end (path 1),\nA ladder leading up (path 2),\nA shadow (path 3),\nAnd a door on the side (path 4).\nWhich one do you choose?")
    choice = get_choice(["1", "2", "3", "4"])
    if choice == "1":
        light_path()
    elif choice == "2":
        ladder_path()
    elif choice == "3":
        shadow_path()
    elif choice == "4":
        door_path()

# This function is called when the user chooses to follow the light
def light_path():
    print("\nYou followed the light and found yourself in a magical land!\nDo you explore it (path 1) or go back (path 2)?")
    choice = get_choice(["1", "2"])
    if choice == "1":
        print("You explored the magical land and had the adventure of a lifetime. Congratulations, you won!\nWho knew a tunnel could lead to such a magical place!")
    elif choice == "2":
        print("You went back and continued to school. You reached on time but missed a magical adventure. Game over.\nSometimes, following the light can lead to magical places!")

# This function is called when the user chooses to climb the ladder
def ladder_path():
    print("\nYou climbed the ladder and found yourself on the roof of your school!\nDo you climb down (path 1) or explore the roof (path 2)?")
    choice = get_choice(["1", "2"])
    if choice == "1":
        print("You climbed down and reached school. Congratulations, you won!\nWho knew a ladder could lead to such a shortcut!")
    elif choice == "2":
        print("You explored the roof and got caught by the school security. You're late for school. Game over.\nNext time, be careful where you explore!")

# This function is called when the user chooses to follow the shadow
def shadow_path():
    print("\nYou followed the shadow and found a secret study room!\nDo you study (path 1) or continue exploring (path 2)?")
    choice = get_choice(["1", "2"])
    if choice == "1":
        print("You studied in the room and learned everything you needed for the test. Congratulations, you won!\nWho knew following a shadow could lead to such knowledge!")
    elif choice == "2":
        print("You continued exploring and got lost. You're late for school. Game over.\nNext time, seize the opportunity when you see it!")

# This function is called when the user chooses to open the door
def door_path():
    print("\nYou opened the door and found a secret library!\nDo you explore it (path 1) or go back (path 2)?")
    choice = get_choice(["1", "2"])
    if choice == "1":
        print("You explored the library and found a book that taught you everything you needed to know for school. Congratulations, you won!\nWho knew a door could lead to such knowledge!")
    elif choice == "2":
        print("You went back and continued to school. You reached on time but missed a great opportunity to learn. Game over.\nSometimes, opening doors can lead to great knowledge!")



if __name__ == "__main__":
    title()
    start()