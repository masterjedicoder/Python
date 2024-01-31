# Import random library
import random

class DiceSim:
    def __init__(self):
        pass

    def roll_dice(self, num_rolls, num_dice):
        # num_rolls and num_dice are integers
        num_rolls, num_dice = int(num_rolls), int(num_dice)
        # If num_dice is 0, then this function will return an empty list
        if num_dice == 0:
            return []
        # Otherwise, this function will roll num_dice dice num_rolls times 
        # and store the sum of each roll into a list
        # Then it should return the list of sums
        else:
            pass

    def mean(lst):
        pass

    def median(lst):
        pass

    def mode(lst):
        pass

    def dice_sim(num_rolls, num_dice):
        pass

if __name__ == '__main__':
    # Ask the user to enter the number of simulations they wish to run
    num_sim = input("Enter the number of Simulations you wish to run: ")
    # If the number of simulations is greater than 0, then run that many simulations.
    if num_sim > 0:
        pass