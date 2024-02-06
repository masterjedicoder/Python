import time

class CrowdSourcing:
    def __init__(self):
        self.isRunning = True
        self.one_name = False
        self.isTaken = False

        self.dot_delay = 1

        self.names_txt = "names.txt"


    def intro(self):
        print("This program is too see if there is a correlation between\nKnowing how to cook and avg grades.\n\nYou will be asked on how you rate yourself on\na scale of 1☆ to 10☆")
        print("☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆")
        print("Please answer the following questions as truthfully as possible\n\n")
        

    # Returns the Full Name of the User
    def name(self):
        """
        The function prompts the user to enter their full name, handles different cases (such as one name
        or multiple names), and returns the user's name.
        :return: the full name of the user.
        """
        while self.isRunning:  # The loop will continue as long as isRunning is True
            try:
                # If the user doesn't have one name
                if not(self.one_name):
                    # Ask for the user's full name
                    name = input("Please enter your full name: ").strip().split(" ")
                
                    # De-bug Mode
                    if "debug" in name:
                        print("Debug Mode is on.\nYou can delete any names from the next list of names:\n")
                        self.debug()

                    # If the user entered one name
                    elif len(name) == 1:
                        # Keep asking until a full name is provided or it's confirmed that the user has only one name
                        print("I'm sorry but, Please enter your full name!")
                        one = input("If you only have one name then please enter [yes|no]: ").lower()

                        # If the user confirms they only have one name, set one_name to True
                        if one == "yes":
                            self.one_name = True
                        else:
                            print("Please enter your Full name this time.\n")
                            # Reset the loop
                        continue

                    # If the user entered two names, do nothing and proceed
                    elif len(name) == 2:
                        check = input(f"Your first name is: {name[0].title()}\nAnd, Your last name is: {name[1].title()}\n\nIs this right? Enter [yes|no] to continue: ").lower()
                        if check == "yes":
                            print("Thank You!")
                            break
                        else:
                            print("I'm Sorry\n")
                            # Restart the Loop again.
                            continue
                    
                    elif len(name) == 3:
                        check = input(f"Your first name is: {name[0].title()}\nAnd, Your Middle Name is: {name[1].title()}\nYour last name is: {name[2].title()}\nIs this right? Enter [yes|no] to continue: ").lower()
                        if check == "yes":
                            print("Thank You!")
                            break
                        else:
                            print("I'm Sorry\n")
                            # Restart the Loop again.
                            continue

                    elif len(name) > 3:
                        print("Your name is pretty long.\n")
                        check = input(f"Your Full name is: {' '.join(name).title()}\nIs this right? Enter [yes|no] to continue: ").lower()
                        if check == "yes":
                            print("Thank You!")
                            break
                        else:
                            print("I'm Sorry\n")
                            # Restart the Loop again.
                            continue
                
                    # Confirm the names entered by the user
                    #print(f"Your first name is: {name[0]}\nYour middle name is: {name[1]}\nYour last name is: {name[2]}\nIs this right?")

                else:
                    # If the user has one name
                    if self.one_name:
                        # Confirm that the user has only one name
                        check = input("It seems like you only have one name is that right?\nEnter [yes|no] to continue: ").lower()
                        if check == "yes":
                            print("Thank You for confirming!")
                            # Ask for the name
                            name = input("Please enter your name: ").lower()
                            break
                        else:
                            print("Stop Trolling...")
                            time.sleep(2)
                            print("Lets try this again.\n---------------------------------------------\n")
                            # Reset one_name to False to ask for the full name again
                            self.one_name = False
                            continue
                        

            except Exception as e:
                print(e)

        return name
    

    def repeated_form(self, name, f_contents):
        if name.title() in f_contents:
            print(f"I'm Sorry {name.title()}, but It seems like you have already taken this survey!\nYou can't take it again\nIf you think this is an error\nThen Please see the Owner\nFor Help.")
            self.isTaken = True
        else:
            print(f"\nHello, {name.title()} It's seems like it is your first time taking this survey! Hello!\n")
            self.isTaken = False


    def append_name(self, name):
        with open(self.names_txt, 'a') as f:
            f.write(name.title() + '\n')


    def debug(self):
        with open(self.names_txt, 'r') as f:
            lines = f.readlines()
            print("Current names in the file:\n------------------------------------------\n")
            print(''.join(lines))  # print the names

        del_names = input("\nPlease enter the name that you would like to delete from the file: ").title()

        new_lines = [line for line in lines if line.strip() != del_names]

        with open(self.names_txt, 'w') as f:
            for line in new_lines:
                f.write(line)

        if len(lines) == len(new_lines):
            print("\nName does not exist in file.")
        else:
            print(f"\nDeleted name: {del_names}")

        print(f"\nCurrent Names in file:\n{''.join(new_lines)}\n")


    def dot(self, numoftimes):
        time.sleep(0.5)
        for _ in range(numoftimes):
            print(".", end="", flush=True)
            time.sleep(self.dot_delay)
        print("\n")

    def main(self):
        self.intro()

        full_name = self.name()
        if isinstance(full_name, list):
            full_name_joined = " ".join(full_name)
        else:
            full_name_joined = full_name
        
        # print(full_name)
        # print(full_name_joined)
        print("\n\n")
       
        with open(self.names_txt, 'r') as f:
            f_contents = f.read()

        self.repeated_form(full_name_joined, f_contents)

        if self.isTaken:
            quit()
        elif not(self.isTaken):
            self.append_name(full_name_joined)

        # Start Survey
        if not(self.isTaken):
            print("Starting Survey", end='')
            self.dot(3)


if __name__ == "__main__":
    cs = CrowdSourcing()
    cs.main()