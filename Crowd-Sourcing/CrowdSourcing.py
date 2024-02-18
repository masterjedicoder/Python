# Imports
from decimal import DivisionByZero
import time

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import mplcursors
import numpy as np

from pywebio.input import input
from pywebio.input import *
from pywebio.output import put_text as print
from pywebio.output import *



class CrowdSourcing:
    def __init__(self):
        self.n_isRunning = True
        self.m_isRunning = True
        self.one_name = False
        self.isTaken = False

        self.dot_delay = 1

        self.names_txt = "names.txt"
        self.data_txt = "data.txt"

        self.mp_g = []


    def intro(self):
        put_text('Survey').style('color: red; font-size: 400px; font-family: Lucida Handwriting; text-decoration: underline; text-weight: bold; text-align: center; text-transform: capitalize; text-shadow: 2px 2px 5px black;')
        print("\nThis program is too see if there is a correlation between\nKnowing how to cook and avg grades.\n\nYou will be asked on how you rate yourself on\na scale of 1☆ to 10☆")
        print("☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆")
        print("Please answer the following questions as truthfully as possible\n\n")
        

    # Returns the Full Name of the User
    def name(self):
        """
        The function prompts the user to enter their full name, handles different cases (such as one name
        or multiple names), and returns the user's name.
        :return: the full name of the user.
        """
        while self.n_isRunning:  # The loop will continue as long as isRunning is True
            try:
                # If the user doesn't have one name
                if not(self.one_name):
                    # Ask for the user's full name
                    name = input("Please enter your full name: ", type=TEXT, required=True).strip().split(" ")
                
                    # De-bug Mode
                    if "debug" in name:
                        print("Debug Mode is on")#, end='')
                        self.dot(3)
                        print("You can delete any names from the next list of names: ")
                        self.debug_names()

                    # If the user entered one name
                    elif len(name) == 1:
                        # Keep asking until a full name is provided or it's confirmed that the user has only one name
                        print("I'm sorry but, Please enter your full name!")
                        one = str(input("If you only have one name then please enter [yes|no]: ")).lower()

                        # If the user confirms they only have one name, set one_name to True
                        if one == "yes":
                            self.one_name = True
                        else:
                            print("Please enter your Full name this time.\n")
                            # Reset the loop
                        continue

                    # If the user entered two names, do nothing and proceed
                    elif len(name) == 2:
                        check = str(input(f"Your first name is: {name[0].title()}\nAnd, Your last name is: {name[1].title()}\n\nIs this right? Enter [yes|no] to continue: ")).lower()
                        if check == "yes":
                            print("Thank You!")
                            break
                        else:
                            print("I'm Sorry\n")
                            # Restart the Loop again.
                            continue
                    
                    elif len(name) == 3:
                        check = str(input(f"Your first name is: {name[0].title()}\nAnd, Your Middle Name is: {name[1].title()}\nYour last name is: {name[2].title()}\nIs this right? Enter [yes|no] to continue: ")).lower()
                        if check == "yes":
                            print("Thank You!")
                            break
                        else:
                            print("I'm Sorry\n")
                            # Restart the Loop again.
                            continue

                    elif len(name) > 3:
                        print("Your name is pretty long.\n")
                        check = str(input(f"Your Full name is: {' '.join(name).title()}\nIs this right? Enter [yes|no] to continue: ")).lower()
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
                        check = str(input("It seems like you only have one name is that right?\nEnter [yes|no] to continue: "), type=TEXT, required=True).lower()
                        if check == "yes":
                            print("Thank You for confirming!")
                            # Ask for the name
                            name = input("Please enter your name: ", type=TEXT, required=True).lower()
                            if ' ' in name:
                                print("Stop Trolling, You said you have only one name but entered multiple names.\n")
                                # Reset one_name to False to ask for the full name again
                                self.one_name = False
                                continue
                            else:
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


    def debug_names(self):
        with open(self.names_txt, 'r') as f:
            lines = f.readlines()
            print("Current names in the file:\n------------------------------------------\n")
            print(''.join(lines))  # print the names

        del_names = input("\nPlease enter the name that you would like to delete from the file: ").title()

        new_lines = [line for line in lines if line.strip() != del_names]

        with open(self.names_txt, 'w') as f:
            for line in new_lines:
                f.write(line)

        # Now, let's delete the name and its data from the data.txt file
        with open(self.data_txt, 'r') as f:
            data_lines = f.readlines()

        new_data_lines = [line for line in data_lines if not line.strip().startswith(del_names)]

        with open(self.data_txt, 'w') as f:
            for line in new_data_lines:
                f.write(line)

        if len(lines) == len(new_lines):
            print("\nName does not exist in file.")
        else:
            print(f"\nDeleted name: {del_names}")

        print(f"\nCurrent Names in file:\n{''.join(new_lines)}\n")

        print("\nDebug Mode Terminated")#, end='')
        self.dot(3)


    def dot(self, numoftimes):
        time.sleep(0.5)
        dots = ""
        for _ in range(numoftimes):
            dots += "."
            time.sleep(self.dot_delay, flush=True)
        print(dots + "\n")


    def cooking_ratings(self):
        while True:
                try:
                    print("\n☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆ ☆")
                    rating = int(input("Please enter your rating (1-10): "))
                    if rating >= 1 and rating <= 10:
                        break
                    else:
                        print("Please enter a rating between 1 and 10")
                except DivisionByZero:
                    print("Please enter a positive number")
                except Exception as e:
                    print(e)
            
        print(f"You rated yourself a {rating}☆ at cooking")
        return rating


    def start_survey(self):
        print("Question 1: Do you know how to cook?")
        print("\nYou will be asked on how you rate yourself on a scale of 1☆ to 10☆")
        print("\n\n1 ≈ You are absolutely horrible at cooking and don't know it.\n\n2 ≈ You can unfreeze foods and store bought foods like frozen noodles")
        for _ in range(2):
            self.dot(3)
        print("10 ≈ You know how to cook and can at the least make breakfast, lunch and dinner for others and do it regularly.")
        cr = self.cooking_ratings()
        while True:
            try:
                cur_mp = int(input("\n\nQuestion 2: What is the current marking period in school? [1-4]: "))
                if not(cur_mp <= 4 and cur_mp >= 0):
                    print("Please enter a number [1-4]")
                    continue
                for mp in range(cur_mp):
                    cmp = float(input(f"\nWhat was you overall marking period average for MP{mp+1}?: "))
                    self.mp_g.append(cmp)
                break
            except DivisionByZero:
                print("Enter a positive number please.")
            except Exception as e:
                print(e)
        return cr


    def rules(self, cook_rates):
        if cook_rates > 7:
            cook = True
        else:
            cook = False
        
        avg_mp = sum(self.mp_g) / len(self.mp_g)

        if avg_mp >= 100:
            grades = 'A++'
        elif avg_mp >= 99:
            grades = 'A+'
        elif avg_mp >= 95:
            grades = 'A'
        elif avg_mp >= 90:
            grades = 'A-'
        elif avg_mp >= 85:
            grades = 'B'
        elif avg_mp >= 80:
            grades = 'C'
        else:
            grades = 'F'

        return grades, avg_mp, cook
    

    def store_data(self, full_name_joined, grades, avg_mp, can_cook):
        with open(self.data_txt, 'a') as f:
            f.write(f"{full_name_joined.title()} : {grades} : {avg_mp} : {can_cook}\n")


    def rule_op(self, grades, can_cook):
        """These messages are a placeholder right now

        Args:
            grades (str): F, C, B, A-, A, A+, A++
            can_cook (bool): Can you cook ar not

        Returns:
            str: a unique message based on results
        """
        if grades == 'A++' and can_cook:
            message = "Incredible! Your grades are top-notch and you can cook! 🌟🍳"
        elif grades == 'A++' and not can_cook:
            message = "Fantastic! You're at the top of your class! How about trying out cooking next? 🌟🍽️"
        elif grades == 'A+' and can_cook:
            message = "Excellent! You're doing great in your studies and you can cook! Keep it up! 💪🍳"
        elif grades == 'A+' and not can_cook:
            message = "Awesome! Your grades are excellent! Cooking could be a fun new challenge for you! 💪🍽️"
        elif grades == 'A' and can_cook:
            message = "Great job! You're acing your studies and you can cook! That's impressive! 🏅🍳"
        elif grades == 'A' and not can_cook:
            message = "Good job on your grades! Cooking could be a fun new challenge for you! 🏅🍽️"
        elif grades == 'A-' and can_cook:
            message = "Well done! You're doing well in your studies and you can cook! Keep going! 📘🍳"
        elif grades == 'A-' and not can_cook:
            message = "Nice work on your grades! Have you considered learning to cook? It's a useful skill! 📘🍽️"
        elif grades == 'B' and can_cook:
            message = "Good effort! You're making progress in your studies and you can cook! 📗🍳"
        elif grades == 'B' and not can_cook:
            message = "You're doing well in your studies! Why not try cooking as a new skill? 📗🍽️"
        elif grades == 'C' and can_cook:
            message = "Keep going! You're learning and growing, and you can cook! That's great! 📙🍳"
        elif grades == 'C' and not can_cook:
            message = "You're making progress! Keep studying and maybe try cooking as a new hobby! 📙🍽️"
        elif grades == 'F' and can_cook:
            message = "Don't worry, everyone has room to improve. And hey, you can cook! That's something to be proud of! 📕🍳"
        elif grades == 'F' and not can_cook:
            message = "Remember, failure is just another stepping stone to success. And cooking could be a fun new skill to learn! 📕🍽️"

        return message


    """
    def create_graph(self):
        with open(self.data_txt, 'r') as f:
            lines = f.readlines()

        # Initialize lists to store the grades and cooking skills
        data = []

        # Iterate over the lines in the file
        for line in lines:
            # Ignore comments
            if line.startswith('//'):
                continue

            # Split the line into components
            parts = line.strip().split(' : ')
            if len(parts) != 4:
                print(f"Skipping line: {line}")
                continue
            name, letter_grade, avg_grade, can_cook = parts

            # Add the data to the list
            data.append((name, letter_grade, float(avg_grade), can_cook == 'True'))

        # Sort the data by grade
        data.sort(key=lambda x: x[2])

        # Separate the sorted data into two lists for plotting
        names, letter_grades, grades, can_cook_list = zip(*data)

        # Create an array for the x-axis
        x = np.arange(len(grades))

        # Create a scatter plot with different colors for the two groups
        scatter = plt.scatter(x, grades, c=can_cook_list, cmap='bwr', alpha=0.5)


        # Create a line plot with different colors for the two groups
        '''
        for i in range(len(grades)):
            if can_cook_list[i]:
                plt.plot(x[i:i+2], grades[i:i+2], color='red')
            else:
                plt.plot(x[i:i+2], grades[i:i+2], color='blue')
        '''

        # Add labels and a legend
        plt.xlabel('Student Index')
        plt.ylabel('Average Grade')
        plt.title('Correlation between Cooking Skills and Grades')

        can_cook_patch = mpatches.Patch(color='red', label='Can Cook')
        cannot_cook_patch = mpatches.Patch(color='blue', label='Cannot Cook')

        plt.legend(handles=[can_cook_patch, cannot_cook_patch], loc='upper left')

        # Calculate the number of cooks and non-cooks
        num_cooks = sum(can_cook_list)
        num_non_cooks = len(can_cook_list) - num_cooks

        # Calculate the average grade for cooks and non-cooks
        avg_grade_cooks = sum(grade for name, letter_grade, grade, can_cook in data if can_cook) / num_cooks
        avg_grade_non_cooks = sum(grade for name, letter_grade, grade, can_cook in data if not can_cook) / num_non_cooks

        # Add a horizontal dotted line for the average grade of each group
        avg_grade_cooks_line = plt.axhline(avg_grade_cooks, color='red', linestyle='dotted', label='Avg Grade (Cooks)')
        avg_grade_non_cooks_line = plt.axhline(avg_grade_non_cooks, color='blue', linestyle='dotted', label='Avg Grade (Non-cooks)')

        # Fit a trend line to the data
        z = np.polyfit(x, grades, 1)
        p = np.poly1d(z)
        trend_line, = plt.plot(x, p(x), "k--", label='Trend Line')

        # Update the legend to include the new lines
        plt.legend(handles=[can_cook_patch, cannot_cook_patch, avg_grade_cooks_line, avg_grade_non_cooks_line, trend_line], loc='upper left')
        
        # Add the additional information to the plot window
        plt.text(0.98, 0.02, f'Number of cooks: {num_cooks}\nNumber of non-cooks: {num_non_cooks}\nAverage grade (cooks): {avg_grade_cooks:.2f}\nAverage grade (non-cooks): {avg_grade_non_cooks:.2f}', transform=plt.gca().transAxes, horizontalalignment='right')

        # Add hover annotations
        cursor = mplcursors.cursor(scatter, hover=True)
        cursor.connect("add", lambda sel: sel.annotation.set_text(f"Grades: {letter_grades[sel.index]},\n        {grades[sel.index]}"))
        
        # Show the plot
        plt.show()
    """

    """
    def grade_to_value(self, grade):
        # Convert a letter grade to a numerical value for plotting
        grade_dict = {'A++': 100, 'A+': 99, 'A': 95, 'A-': 90, 'B': 85, 'C': 80, 'F': 50}
        return grade_dict.get(grade, 50)  # Default to 50 if the grade is not recognized
    """


    def main(self):
        while self.m_isRunning:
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

            # Start Survey
            if not(self.isTaken):
                print("Starting Survey")#, end='')
                self.dot(3)
                cook_rates = self.start_survey()
                grades, avg_mp, can_cook = self.rules(cook_rates)
                print("\n\nGrades: ", grades)
                print("Can Cook: ", can_cook)

                message = self.rule_op(grades, can_cook)
                self.append_name(full_name_joined)
                self.store_data(full_name_joined, grades, avg_mp, can_cook)
                print("\n"+message+"\n\n")



            """
            # self.isTaken = True
            while True:
                try:
                    is_create_graph = str(input("Do you wish to create a graph? Enter [yes|no]: ")).lower()
                    if is_create_graph == 'yes' or is_create_graph == 'no':
                        if is_create_graph == "yes":
                            self.create_graph()
                            break
                        else:
                            break
                    else:
                        print("Please enter either [yes|no]")
                        continue
                except Exception as e:
                    print(e)
            """
            while True:
                try:
                    iscontinue  = str(input("\nDo you wish to start another survey? Enter [yes|no] to continue: ")).lower()
                    if iscontinue == 'yes' or iscontinue == 'no':
                        break
                    else:
                        print("Please enter either [yes|no]")
                        continue

                except KeyboardInterrupt:
                    print("\nProgram interrupted by a user. Exiting...")
                    continue
                except Exception as e:
                    print(e)

            if iscontinue == "no":
                print("Thank You! For your contribution! Heres a Cookie! 🍪")
                self.m_isRunning = False
                self.isTaken = False
            else:
                # Repeat Program
                print("\n\n\n##########################################################################################")
                print(r"""
    -------------- |\  | |‾‾‾ \    /\    /   |‾‾‾ |   | |‾‾‾| \    / |‾‾‾ \   / --------------
    -------------- | \ | |---  \  /  \  /    |--| |   | |-\-|  \  /  |---  \|/  --------------
    -------------- |  \| |___   \/    \/     ___| |___| |  \    \/   |___   |   --------------
                    """)
                print("\n\n\n##########################################################################################")
                self.isTaken = False
