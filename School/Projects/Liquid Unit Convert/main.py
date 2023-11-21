import os

# Dictionary of units with their conversion factors and full names
units = {
    'gal': {'factor': 1, 'full_name': 'gallon'},  # 1 gallon is the base unit
    'qt': {'factor': 4, 'full_name': 'quart'},  # 1 gallon is 4 quarts
    'pt': {'factor': 8, 'full_name': 'pint'},  # 1 gallon is 8 pints
    'c': {'factor': 16, 'full_name': 'cup'}  # 1 gallon is 16 cups
}

def getSetup():
    # This function prints the introduction message for the Liquid Converter program
    t = """
        Liquid Converter
        This code will convert the units to what you desire
        You can use the units full name or their symbols
        """
    # The introduction message is centered according to the terminal size
    lines = t.split('\n')
    centered_lines = [line.center(os.get_terminal_size().columns) for line in lines]
    centered_s = '\n'.join(centered_lines)
    print(centered_s)

def getUserInput():
    # This function gets the user's input for the unit of measurement and the amount
    while True:
        try:
            userMeasurement = str(input("Enter your unit of measurement: ")).lower()  # The unit of measurement input is converted to lowercase
            userAmt = int(input("Enter the amount: "))  # The amount is an integer
            
            # Check if the user's input matches the full name of a unit
            for unit in units:
                if units[unit]['full_name'] == userMeasurement:
                    userMeasurement = unit
                    break
            
            # Check if the user's input is a valid unit
            if userMeasurement not in units:
                raise ValueError("Invalid unit of measurement. Please try again.")
            
            return userMeasurement, userAmt
        except ValueError as e:
            print(f'Error: {e}')  # If there's an error, it's printed and the loop continues

def getConversion(userMeasurement, userAmt):
    # This function converts the user's amount to the base unit (gallons), then calculates the equivalent amounts in other units
    val_Base = userAmt / units[userMeasurement]['factor']  # Convert to base unit
    num_gal = val_Base * units['gal']['factor']  # Convert to gallons
    num_qt = val_Base * units['qt']['factor']  # Convert to quarts
    num_pt = val_Base * units['pt']['factor']  # Convert to pints
    num_cup = val_Base * units['c']['factor']  # Convert to cups
    return num_gal, num_qt, num_pt, num_cup

def getFinalOutput(userMeasurement, userAmt, num_gal, num_qt, num_pt, num_cup):
    # This function prints the final output, showing the user's amount in all units
    print(f"""
{userAmt} {units[userMeasurement]['full_name']} is equal to: 
    {num_gal} {units['gal']['full_name']}(s),
    {num_qt} {units['qt']['full_name']}(s),
    {num_pt} {units['pt']['full_name']}(s),
    {num_cup} {units['c']['full_name']}(s)
          """)

def main():
    # This is the main function that calls all other functions
    getSetup()
    userMeasurement, userAmt = getUserInput()
    num_gal, num_qt, num_pt, num_cup = getConversion(userMeasurement, userAmt)
    getFinalOutput(userMeasurement, userAmt, num_gal, num_qt, num_pt, num_cup)

if __name__ == "__main__":
    main()  # The main function is called when the script is run directly