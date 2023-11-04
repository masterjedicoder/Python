def guess_number(n):
    low = 1
    high = n

    # Ask once if the number is even or odd
    print("Is your number even (E) or odd (O)?")
    property = input().upper()

    # If the number is even, only consider even numbers
    if property == 'E':
        low = 2
        if high % 2 != 0:
            high -= 1

    # If the number is odd, only consider odd numbers
    elif property == 'O':
        if low % 2 == 0:
            low += 1
        if high % 2 == 0:
            high -= 1

    # Ask if the number ends in a certain digit
    print("Does your number end in a certain digit (0-9)?")
    end_digit = int(input())
    
    # Filter out numbers that don't end in the specified digit
    low = max(low, end_digit)
    high = min(high, n - n % 10 + end_digit)
    
    # Ask if the number is divisible by a certain number
    print("Is your number divisible by a certain number?")
    divisor = int(input())
    
    # Filter out numbers that aren't divisible by the specified number
    low = max(low, ((low + divisor - 1) // divisor) * divisor)
    high = min(high, (high // divisor) * divisor)

    while low <= high:
        mid = low + (high - low) // 2

        # Make sure mid has the same parity as low and high
        if mid % 2 != low % 2:
            mid += 1

        print(f"My guess is {mid}. Is it too high (H), too low (L), or correct (C)?")
        feedback = input().upper()

        if feedback == 'H':
            high = mid - 2
        elif feedback == 'L':
            low = mid + 2
        elif feedback == 'C':
            print("Great! I guessed your number.")
            return mid

# Call the function with an upper limit of 10000
guess_number(10000)