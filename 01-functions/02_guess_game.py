import random

UPPER_LIMIT = 100
LOWER_LIMIT = 0

def check_range(num, min, max):
    return num >= min and num <= max

def player_guess():
    num = random.randint(LOWER_LIMIT, UPPER_LIMIT)
    print("[DBG] %d" % (num))
    guess = 0
    while guess != num:
        guess = int(input("Pick a number (" + str(LOWER_LIMIT) + "," + str(UPPER_LIMIT) + "): "))
        if check_range(guess, LOWER_LIMIT, UPPER_LIMIT) == True:
            if num < guess:
                print("The number is too great.")
            else:
                print("The number is too low.")
        else:
            print("OUT OF RANGE! (" + str(LOWER_LIMIT) + "," + str(UPPER_LIMIT)+ ")")
    print("---MATCH!!!---")
    return

player_guess()