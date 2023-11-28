class Grocery():
    def __init__(self):
        self.drink = ["water", "milk", "orange juice", "coffee", "tea"]
        self.food = ["bread", "tofu", "apples", "vegetable stir fry", "rice"]

    def print_list(self):
        print("\n\t\t Grocery Lists:\n")
        print(f" Drinks: \n\t- {', '.join(self.drink).title()}")
        print(f" Foods: \n\t- {', '.join(self.food).title()}")

    def modify_list(self, action, item, category):
        if action == 'add':
            category.append(item)
        elif action == 'remove':
            if item in category:
                category.remove(item)
        elif action == 'clear':
            category.clear()

    def run(self):
        while True:
            self.print_list()
            user_input = str(input("\nWhat do you want to do? Add, Remove or Clear the lists? Type Stop to end: ")).lower()
            print()
            if user_input == 'stop' or user_input == 's':
                break
            if user_input != 'clear':
                user_item = str(input("Which item do you want to add or remove?")).lower()
                print()
            user_category = str(input("Which category does this item belong to? Drink or Food?")).lower()
            print()
            if user_category == 'drink':
                if user_input != 'clear':
                    self.modify_list(user_input, user_item, self.drink)
                else:
                    self.modify_list(user_input, None, self.drink)
            elif user_category == 'food':
                if user_input != 'clear':
                    self.modify_list(user_input, user_item, self.food)
                else:
                    self.modify_list(user_input, None, self.food)
        self.print_list()
        print("\n Thank You for trying".title())

grocery = Grocery()
grocery.run()
