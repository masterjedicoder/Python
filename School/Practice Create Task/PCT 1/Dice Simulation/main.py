import random

class Dice:
    def __init__(self):
        self.dice_states = [1, 2, 3, 4, 5, 6]
    
    def roll_dice(self, num_rolls, num_dice):
        if num_dice == 0:
            return []
        else:
            # Initialize an empty list to store the sum of dice rolls for each roll
            roll_sums = []
            for _ in range(num_rolls):
                # Use a list comprehension to roll the dice num_dice times
                # Then sum the results and append to roll_sums
                roll_sums.append(sum(random.choice(self.dice_states) for _ in range(num_dice)))
        return roll_sums  # Return the list of roll sums
    
    def mean(self, lst):
        # Calculate the sum of all elements in the list
        # Then divide it by the number of elements in the list
        return sum(lst) / len(lst)
    
    def median(self, lst):
        lst.sort()  # Sort the list in ascending order
        m = len(lst) - 1  # Get the index of the last element in the list
        
        # Return the average of the middle element(s)
        return (lst[m // 2] + lst[(m + 1) // 2]) / 2
        # If the list length is odd, it returns the middle element
        # If the list length is even, it returns the average of the two middle elements1

    def mode(self, lst):
        # Convert the list to a set to remove any duplicate elements
        # Then find the element that appears most frequently in the original list
        return max(set(lst), key=lst.count)

    def dice_sim(self, num_rolls, num_dice):
        roll_sums = self.roll_dice(num_rolls, num_dice)
        if roll_sums == []:
            print("No dice were rolled")
        else:
            print(f"{num_dice} dice were rolled, {num_rolls} times")
            print(f"The smallest possible sum was {num_dice}")
            print(f"The largest possible sum was {6 * num_dice}")
            print(f"The mean (average) of the list of roll sums was {self.mean(roll_sums)}")
            print(f"The median of the list of roll sums was {self.median(roll_sums)}")
            print(f"The mode of the list of roll sums was {self.mode(roll_sums)}")


dice = Dice()
while True:
    num_sims = int(input("\nHow many simulations? "))
    print("---------------------------------------- ")
    num_sim = 1
    if num_sims > 0:
        print(f"Simulation #{num_sim}")
        num_rolls = int(input("\nHow many rolls? "))
        num_dice = int(input("\nPlease Input the number of dice: "))
        dice.dice_sim(num_rolls, num_dice)
        num_sim += 1
    else:
        print("Num of Simulations must be greater than 0")