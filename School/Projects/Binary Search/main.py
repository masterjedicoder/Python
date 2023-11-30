
range = 1, 100

def binary_search(mid, user_input):
    low = range[0]
    high = range[1]
    print(user_input)
    

def find_mid(high, low):
    mid = (low + high) / 2
    return mid

def get_user_input():
    print("Type 'C' for correct, 'L' for too low, 'H' for too high")
    inp = str(input("Is The Answer Correct, Too Low, or Too High?")).lower()
    return inp

def get_lower():
    pass

def get_higher():
    pass

def get_equal():
    pass

def run():
    low, high = range[0], range[1]
    mid = find_mid(high, low)
    user_input = get_user_input()
    binary_search(mid, user_input)

if __name__ == "__main__":
    run()