# 1. Write a function that computes the volume of a sphere given its radius: 4/3pi*r^3
import math

def vol(rad):
    return 4/3*math.pi*rad**3
print(vol(2))

# 2. Write a function that checks whether a number is in a given range (inclusive of high and low)
def ran_check(num,low,high):
    return num in range(low, high+1)
print(ran_check(5,2,7), ran_check(3,1,10))

# 3. Write a Python function that accepts a string and calculates the number of upper case letters and lower case letters.
def up_low(s):
    letters = {"up":0, "lo":0}
    for char in s:
        if char.isupper() == True:
            letters["up"] += 1
        elif char.islower():
            letters["lo"] += 1
        else:
            pass
    print(f'Original String :  {s}')
    print(f'No. of Upper case characters :  {letters["up"]}')
    print(f'No. of Lower case Characters :  {letters["lo"]}')
s = 'Hello Mr. Rogers, how are you this fine Tuesday?'
up_low(s)

# 4. Write a Python function that takes a list and returns a new list with unique elements of the first list.
def unique_list(lst):
    return list(set(lst))
print(unique_list([1,1,1,1,2,2,3,3,3,3,4,5]))

# 5. Write a Python function to multiply all the numbers in a list.
def multiply(numbers):
    prod = 1
    for num in numbers:
        prod *= num
    return prod
print(multiply([1,2,3,-4]))

# 6. Write a Python function that checks whether a word or phrase is palindrome or not.
def palindrome(s):
    str = s.replace(' ', '')
    return str == str[::-1]
print(palindrome("madam"), palindrome("kayak"), palindrome("racecar"), palindrome("nurses run"))

# 7. Write a Python function to check whether a string is pangram or not. (Assume the string passed in does not have any punctuation)
# Pangrams are words or sentences containing every letter of the alphabet at least once.
import string

def ispangram(str1, alphabet=string.ascii_lowercase):
    abc = [char for char in alphabet]
    str1 = str1.lower()
    for char in str1:
        if char.isalpha and char in abc:
            abc.pop(abc.index(char))
            if len(abc) == 0:
                return True
    return False
print(ispangram("The quick brown fox jumps over the lazy dog"))

def ispangram2(str1, alphabet=string.ascii_lowercase):
    abc = set(alphabet)
    str1 = str1.replace(' ', '')
    str1 = set(str1.lower())
    return str1 == abc
print(ispangram2("The quick brown fox jumps over the lazy dog"))

