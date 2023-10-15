import sys


password = input("Enter password: ")
special_characters = "!@#$%^&\*()-+?\_=,\<\>/"
numbers = "0123456789"

while True:
    if password.islower() and password.isupper() and password in special_characters and not password.isspace and len(password) >= 8 and password in numbers:
        print("Password is Valid")
        sys.exit()
    else:
        if not password.islower():
            print("No lowercase letter")
        elif not password.isupper():
            print("No uppercase letter")
        elif password.isspace():
            print("No spaces allowed")
        elif len(password) < 8:
            print("Make the password at least 8 digits")
        elif not password in numbers:
            print("Include a number")
        else:
            print("No special character '!@#$%^&\*()-+?\_=,\<\>/'")