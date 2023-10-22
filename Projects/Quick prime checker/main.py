num = range(1,1000)

def is_prime(num):
    for x in range(2,num):
        if (x%num) == 0:
            return False
        return True