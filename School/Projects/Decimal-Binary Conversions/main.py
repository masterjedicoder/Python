lst = []

def ask():
    while True:
        conv = str(input("Enter [B] to change binary to decimal or [D] to change decimal to binary: "))
        try:
            if conv.lower() == "b":
                return "b"
            elif conv.lower() == "d":
                return "d"
            else:
                raise ValueError("\nInvalid input. Please enter either 'B' or 'D'.\n")
        except ValueError as e:
            print(e)

def bin_dec(num):
    bine = str(num)
    leng = len(bine)
    dec = 0
    for i in range(leng):
        # Convert the binary digit to an integer
        dgt = int(bine[i])
        # Calculate the power of 2 for the current position
        pwr = 2 ** (leng - i - 1)
        dec += dgt * pwr
    return dec


def dec_bin(num):
        if num >= 1:
            dec_bin(num//2)
        lst.append(str(num % 2))
        return ''.join(lst)

def main():
    is_running = True
    while is_running:
        var = ask()
    
        if var == "b":
            num = input("\nEnter a binary number: ")
            inv_dgt_fnd = False
            for char in num:
                if int(char) > 1:
                    print("\nInvalid binary number\n")
                    inv_dgt_fnd = True
                    break
            if not inv_dgt_fnd:
                num = bin_dec(num)
                print(f"\nThe Decimal Form is: {num}\n")
                
        else:
            num = int(input("\nEnter a decimal number: "))
            num = dec_bin(num)
            print(f"\nThe Binary Form is: {num}\n")
            lst.clear()


if __name__ == "__main__":
    main()