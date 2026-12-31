def check_even(no):
    if(no % 2 == 0):
        return True
    else:
        return False

result = check_even(11)

if(result == True):
    print("it is even number.")
else:
    print("it is odd number.")
