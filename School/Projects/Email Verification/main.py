import sys


email = str(input("Please enter an email address to verify: "))
print("The email address you have entered is: "+email)

"""
email = email.strip().lower()
while True:
    if not "@" in email:
        print("Invalid email")  
        print("please include an @")
        
    elif not email[-4:] in ".com.org.edu.gov.net":
        print("Invalid email")
        print("missing email address")
    elif not  in email[-4:]:
        print("Invalid email")
        print("missing email address")
    else:
        print("Valid email address")
    sys.exit()
"""