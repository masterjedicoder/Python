# Importing required libraries
import random

# Defining the HolidayRating class
class HolidayRating:
    def __init__(self):
        # Initializing good and bad traits
        self.good_traits = ["Resourceful", "Observant", "Independent"]
        self.bad_traits = ["Naughty", "Cynical", "Bad"]

    # Method to display the headline
    def display_headline(self):
        print("\n" + "Holiday Rating Program".center(62) + "\n")

    # Method to display traits
    def display_traits(self, traits, list_name):
        print(f"{list_name}: {', '.join(traits)}")

    # Method to get user input
    def get_user_input(self):
        # Getting the user's name
        self.name = input("What is your name, young one? ").title()
        print()

        # Getting the user's good traits
        good_traits_user = input("Please input three more adjectives into the Good List, separated by commas and spaces: ").split(', ')
        print()

        # Getting the user's bad traits
        bad_traits_user = input("Please input three more adjectives into the Bad List, separated by commas and spaces: ").split(', ')
        print()

        # Getting the user's rating
        self.user_rating = int(input("How Good have You been(1-10), remember no lying Santa can see everything: "))
        print()

        # Extending the traits lists with the user's traits
        self.good_traits.extend(good_traits_user)
        self.bad_traits.extend(bad_traits_user)

        # Displaying the updated traits lists
        self.display_traits(self.good_traits, "Good List")
        self.display_traits(self.bad_traits, "Bad List")

    # Method to generate real rating
    def generate_real_rating(self):
        self.real_rating = random.randint(1, 10)

    # Method to compare ratings
    def compare_ratings(self):
        if self.real_rating == self.user_rating:
            print("OMG, you’re never going to believe this, but Santa thinks you were that score too!")
        elif self.real_rating < 5:
            self.display_result(random.choice(self.bad_traits).title(), "coal")
        elif self.real_rating >= 5 and self.real_rating < 10:
            self.display_result(random.choice(self.good_traits).title(), "a good amount of presents")
        elif self.real_rating == 10:
            self.display_result(random.choice(self.good_traits).title(), "a TON of presents")

    # Method to display result
    def display_result(self, nickname, gift):
        print(f"Thank you for holding. This is your automated message. Your nickname is {nickname} {self.name}. Please expect {gift} this year. For further assistance, please press 1. Goodbye.")

    # Method to run the program
    def run(self):
        self.display_headline()
        self.get_user_input()
        self.generate_real_rating()
        self.compare_ratings()

# Creating an object of the class and running the program
program = HolidayRating()
program.run()
