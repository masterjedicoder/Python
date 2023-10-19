print("Password Verification")
special_char = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '+', '?', '/', '_', '=', ',', '<', '\\', '>']
numbers = "0123456789"
    
def main():
    running = True
    while running:
        password = input("Enter password: ")
        mixed = any(password.islower() for passw in password) and any(password.isupper() for passw in password)
        if len(password) > 12:
            print("Password too long")
        elif len(password) == 0:
            print("There is no password")
        elif len(password) < 6:
            print("Password too short")
        elif not mixed:
            print("Password must have upper case AND lower case")
        else:
            print("Password Verified!")
            running = False
          
if __name__ == "__main__":
    main()