class VigenereCipher():
    def __init__(self):
        # Define the alphabet that will be used for the cipher
        self.alphabet = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'

    def vigenere_cipher(self, string, key, mode):
        """This function encodes or decodes using vigenere cipher

        Args:
            string (message): The message the user wants to cipher or decipher
            key (shift): the shifts to be used for encoding or decoding the message
            mode (encode/decode): encodes or decodes the message

        Returns:
            result: Return the result
        """
        # Initialize the result string
        result = "" 

        # Initialize a counter for the key index
        key_index = 0

        # Iterate over each character in the input string
        for char in string:
            # Check if the character is a letter
            if char.isalpha(): 
                # Find the new index for the character after the shift
                shift = self.alphabet.index(key[key_index % len(key)])
                if mode == 'decode':
                    shift = -shift
                index = (self.alphabet.index(char) + shift) % 52 

                # Add the shifted character to the result string
                result += self.alphabet[index] 

                # Increment the key index
                key_index += 1
            else:
                # If the character is not a letter, add it to the result string
                result += char

        # Return the final result string
        return result

    def user_input(self):
        # Ask the user to encode or decode
        mode = str(input("Do you want to 'encode' or 'decode'? ")).lower()
        while mode not in ['encode', 'decode']:
            print("Please enter either 'encode' or 'decode'.")
            mode = str(input("Do you want to 'encode' or 'decode'? ")).lower()

        # Ask the user for the message to encode/decode
        string = input("Message: ")

        # Ask the user for the shift key
        key = input("Key: ")
        while ' ' in key or len(key) > len(string.replace(' ', '')) or key == '':
            print("Key should not contain spaces, should not be empty, and its length should not be greater than the length of the message excluding spaces.")
            key = input("Key: ")

        # Return the user's inputs
        return mode, string, key

    def run(self):
        # Get the user's inputs
        mode, string, key = self.user_input()

        # Print the result of the Vigenère cipher
        print(self.vigenere_cipher(string, key, mode))

# Create an instance of the VigenereCipher class
program = VigenereCipher()

# Run the Vigenere cipher program
program.run()
