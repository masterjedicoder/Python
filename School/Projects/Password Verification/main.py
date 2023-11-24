def has_lowercase(password):
    for char in password:
        if char.islower():
            return True
    return False

def has_uppercase(password):
    for char in password:
        if char.isupper():
            return True
    return False

def has_digit(password):
    for char in password:
        if char.isdigit():
            return True
    return False

def has_special_char(password, special_char):
    for char in password:
        if char in special_char:
            return True
    return False

def has_no_spaces(password):
    return ' ' not in password

def is_long_enough(password):
    return len(password) >= 6

def is_not_too_long(password):
    return len(password) <= 12

special_char = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '+', '?', '/', '_', '=', ',', '<', '\\', '>']
valid = False
while not valid:
    password = input("Enter a password: ")
    reasons = []
    if not has_lowercase(password):
        reasons.append("Needs at least one lowercase letter.")
    if not is_long_enough(password):
        reasons.append("Too short. Must have at least 6 characters.")
    if not has_uppercase(password):
        reasons.append("Needs at least one uppercase letter.")
    if not has_digit(password):
        reasons.append("Needs at least one digit.")
    if not has_special_char(password, special_char):
        reasons.append("Needs at least one special character.")
    if not has_no_spaces(password):
        reasons.append("Password should not contain spaces.")
    if not is_not_too_long(password):
        reasons.append("Too long. Must have at most 12 characters.")
    if reasons:
        print("Invalid password. Here are the reasons:")
        for reason in reasons:
            print(" - " + reason)
    else:
        valid = True
        print("Password is valid.")
