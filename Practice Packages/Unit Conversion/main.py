# Define conversion factors relative to base units (meters for length, liters for volume, grams for mass)
units = {
    # Length units
    'm': {'factor': 1, 'full_name': 'meter', 'type': 'length'},
    'cm': {'factor': 100, 'full_name': 'centimeter', 'type': 'length'},
    'mm': {'factor': 1000, 'full_name': 'millimeter', 'type': 'length'},
    'in': {'factor': 39.3701, 'full_name': 'inch', 'type': 'length'},
    'ft': {'factor': 3.28084, 'full_name': 'foot', 'type': 'length'},
    'yd': {'factor': 1.09361, 'full_name': 'yard', 'type': 'length'},
    'km': {'factor': 0.001, 'full_name': 'kilometer', 'type': 'length'},
    'mi': {'factor': 0.000621371, 'full_name': 'mile', 'type': 'length'},
    'nmi': {'factor': 0.000539957, 'full_name': 'nautical mile', 'type': 'length'},

    # Area units
    'sqm': {'factor': 1, 'full_name': 'square meter', 'type': 'area'},
    'sqkm': {'factor': 0.000001, 'full_name': 'square kilometer', 'type': 'area'},
    'sqft': {'factor': 10.7639, 'full_name': 'square foot', 'type': 'area'},
    'acre': {'factor': 0.000247105, 'full_name': 'acre', 'type': 'area'},

    # Volume units
    'l': {'factor': 1, 'full_name': 'liter', 'type': 'volume'},
    'cl': {'factor': 100, 'full_name': 'centiliter', 'type': 'volume'},
    'm3': {'factor': 1, 'full_name': 'cubic meter', 'type': 'volume'},
    'ft3': {'factor': 35.3147, 'full_name': 'cubic foot', 'type': 'volume'},
    'qt': {'factor': 1.05669, 'full_name': 'quart', 'type': 'volume'},
    'gal': {'factor': 0.264172, 'full_name': 'gallon', 'type': 'volume'},
    'ml': {'factor': 1000, 'full_name': 'milliliter', 'type': 'volume'},

    # Mass units
    'g': {'factor': 1, 'full_name': 'gram', 'type': 'mass'},
    't': {'factor': 0.000001, 'full_name': 'tonne', 'type': 'mass'},
    'mg': {'factor': 1000, 'full_name': 'milligram', 'type': 'mass'},
    'ug': {'factor': 1000000, 'full_name': 'microgram', 'type': 'mass'},
    'ng': {'factor': 1000000000, 'full_name': 'nanogram', 'type': 'mass'},
    'oz': {'factor': 0.035274, 'full_name': 'ounce', 'type': 'mass'},
    'lb': {'factor': 0.00220462, 'full_name': 'pound', 'type': 'mass'},
    'kg': {'factor': 0.001, 'full_name': 'kilogram', 'type': 'mass'},
    'ton': {'factor': 0.00000110231, 'full_name': 'ton', 'type': 'mass'},

    # Time units
    's': {'factor': 1, 'full_name': 'second', 'type': 'time'},
    'ms': {'factor': 1000, 'full_name': 'millisecond', 'type': 'time'},
    'min': {'factor': 0.0166667, 'full_name': 'minute', 'type': 'time'},
    'h': {'factor': 0.000277778, 'full_name': 'hour', 'type': 'time'},
    'day': {'factor': 0.0000115741, 'full_name': 'day', 'type': 'time'},
    'week': {'factor': 0.00000165344, 'full_name': 'week', 'type': 'time'},
    'month': {'factor': 0.000000380517, 'full_name': 'month', 'type': 'time'},
    'year': {'factor': 0.0000000317098, 'full_name': 'year', 'type': 'time'}
}

# This function converts one unit to another.
def convert_units(value, from_unit, to_unit):
    try:
        # Convert units to lower case for consistency
        from_unit = from_unit.lower()
        to_unit = to_unit.lower()

        # Check if the units are compatible. Units are compatible if they are of the same type.
        if units[from_unit]['type'] != units[to_unit]['type']:
            raise ValueError(f"Cannot convert from {units[from_unit]['type']} to {units[to_unit]['type']}.")

        # Convert from the original unit to the base unit. The base unit is a standard unit of measurement.
        value_in_base_unit = value / units[from_unit]['factor']

        # Convert from the base unit to the target unit. The target unit is the unit we want to convert to.
        value_in_target_unit = value_in_base_unit * units[to_unit]['factor']

        return value_in_target_unit
    except KeyError:
        raise ValueError(f"The unit '{from_unit}' or '{to_unit}' is not recognized.")

# This function prints the available units.
def print_units():
    # Get the unique types of units. A type of unit could be length, weight, etc.
    unit_types = set(data['type'] for data in units.values())

    # Ask the user which types of units they want to see
    print("The available types of units are:")
    for i, unit_type in enumerate(unit_types, start=1):
        print(f"{i}. {unit_type.capitalize()}")

    # Get the user's choice of unit types
    chosen_types = input("Enter the numbers of the types of units you want to see, separated by commas: ").split(',')
    chosen_types = [list(unit_types)[int(i)-1] for i in chosen_types]

    print("\nThe available units are:")

    # Sort the units by type for better organization
    sorted_units = sorted(units.items(), key=lambda x: x[1]['type'])

    # Initialize the current type
    current_type = sorted_units[0][1]['type']
    if current_type in chosen_types:
        print(f"\n{current_type.capitalize()} units:")

    # Print the units of the chosen types
    for unit, data in sorted_units:
        # If the type changes, print a new title
        if data['type'] != current_type:
            current_type = data['type']
            if current_type in chosen_types:
                print(f"\n{current_type.capitalize()} units:")

        # Print the unit and its full name
        if current_type in chosen_types:
            print(f"\t{unit} ({data['full_name']})")

# This function gets the user input and converts the units.
def get_user_input_and_convert():
    while True:
        try:
            # Get user input for the value and units
            value = float(input("Enter the value you want to convert: ").replace(',', ''))
            from_unit = str(input("Enter the unit you are converting from: "))
            to_unit = str(input("Enter the unit you are converting to: "))

            # Convert the units and print the result
            result = convert_units(value, from_unit, to_unit)
            print(f"{value:,} {from_unit} is equal to {result:,} {to_unit}.")
            break
        except ValueError as e:
            # If there's an error, print the error message and ask for input again
            print(f"Error: {e}")

# This is the main function.
def main():
    # First, print the available units
    print_units()
    # Then, get the user input and convert the units
    get_user_input_and_convert()

# Run the main function
if __name__ == "__main__":
    main()
