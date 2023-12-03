class CaesarCipher():
    def __init__(self):
        # Define the alphabet that will be used for the cipher
        self.alphabet = 'abcdefghijklmnopqrstuvwxyz'

    def caesar_cipher(self, string, shift):
        # Initialize the result string
        result = "" 

        # Iterate over each character in the input string
        for char in string: 
            # Check if the character is a letter
            if char.isalpha(): 
                # Find the new index for the character after the shift
                # The modulus operation ensures that the index loops back to the start if it exceeds the length of the alphabet
                index = (self.alphabet.index(char) + shift) % 26 

                # Add the shifted character to the result string
                result += self.alphabet[index] 
            else:
                # If the character is not a letter, add it to the result string as is
                result += char

        # Return the final result string
        return result

    def user_input(self):
        # Ask the user for the message to encode/decode
        string = input("Message: ").lower()

        # Ask the user for the shift key
        shift = int(input("Shift: "))

        # Return the user's inputs
        return string, shift

    def run(self):
        # Get the user's inputs
        imp, shift = self.user_input()

        # Print the result of the Caesar cipher
        print(self.caesar_cipher(imp, shift))

# Create an instance of the CaesarCipher class
program = CaesarCipher()

# Run the Caesar cipher program
program.run()
