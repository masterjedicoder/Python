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

def has_at(password, at):
    for char in password:
        if char in at:
            return True
    return False

def has_at(password, at):
    for char in password:
        if char in at:
            return True
    return False

def has_no_spaces(password):
    return ' ' not in password

def is_long_enough(password):
    return len(password) >= 6

def is_not_too_long(password):
    return len(password) <= 12

at = '@'
special_char = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '+', '?', '/', '_', '=', ',', '<', '>', '\\']
print(special_char)
valid = False
while not valid:
    password = input("Enter aan email: ")
    print(password)
    reasons = []
    if not has_at(password, at):
        reasons.append("Needs @.")
    else:
        password.split('@')
        mailbox_name, domain = password
        if has_special_char(domain, at):
            reasons.append("Needs must not contain special characters.")
        if not has_lowercase(mailbox_name):
            reasons.append("Needs at least one lowercase letter.")
        if not is_long_enough(mailbox_name):
            reasons.append("Too short. Must have at least 6 characters.")
        if not has_uppercase(password):
            reasons.append("Needs at least one uppercase letter.")
        if not has_digit(mailbox_name):
            reasons.append("Needs at least one digit.")
        if not has_no_spaces(mailbox_name):
            reasons.append("Password should not contain spaces.")
        if not is_not_too_long(mailbox_name):
            reasons.append("Too long. Must have at most 12 characters.")
    
    if reasons:
        print("Invalid password. Here are the reasons:")
        for reason in reasons:
            print(" - " + reason)
    else:
        valid = True
        print("Password is valid.")
