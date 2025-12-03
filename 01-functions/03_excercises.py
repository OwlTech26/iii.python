# 1. LESSER OF TWO EVENS: Write a function that returns the lesser of two given numbers if both numbers are even, but returns the greater if one or both numbers are odd
def lesser_of_two_evens(a,b):
    if a % 2 == 0 and b % 2 == 0:
        return min(a, b)
    else:
        return max(a, b)
print(lesser_of_two_evens(2,4), lesser_of_two_evens(2,5))


# 2. ANIMAL CRACKERS: Write a function takes a two-word string and returns True if both words begin with same letter
def animal_crackers(text):
    animals = text.split()
    return animals[0][0] == animals[1][0]
print(animal_crackers('Levelheaded Llama'), animal_crackers('Crazy Kangaroo'))

# 3. MAKES TWENTY: Given two integers, return True if the sum of the integers is 20 or if one of the integers is 20. If not, return False
def makes_twenty(n1,n2):
    return (n1 + n2) == 20 or n1 == 20 or n2 == 20
print(makes_twenty(20,10), makes_twenty(12,8), makes_twenty(2,3))

# 4. OLD MACDONALD: Write a function that capitalizes the first and fourth letters of a name
def old_macdonald(name):
    if len(name) > 3:
        return name[:3].capitalize() + name[3:].capitalize()
    else:
        return 'Too short name!'
print(old_macdonald('macdonald'))

# 5. MASTER YODA: Given a sentence, return a sentence with the words reversed
def master_yoda(text):
    return ' '.join(text.split()[::-1])
print(master_yoda('I am home'), master_yoda('We are ready'))

# 6. ALMOST THERE: Given an integer n, return True if n is within 10 of either 100 or 200
def almost_there(n):
    return abs(100-n)<=10 or abs(200-n)<=10
print(almost_there(90), almost_there(104), almost_there(150), almost_there(209))

# 7. Given a list of ints, return True if the array contains a 3 next to a 3 somewhere.
def has_33(nums):
    found = [False, 0]
    for i in range(0, len(nums) - 1):
        if nums[i:i+2] == [3,3]: # if nums[i] == 3 and if nums[i+1] == 3
            return True
    return False
print(has_33([1, 3, 3]), has_33([1, 3, 1, 3]), has_33([3, 1, 3]))

# 8. PAPER DOLL: Given a string, return a string where for every character in the original there are three characters
def paper_doll(text):
    ret_str = ""
    for letter in text:
        ret_str += 3*letter
    return ret_str
print(paper_doll('Hello'), paper_doll('Mississippi'))

# 9. BLACKJACK: Given three integers between 1 and 11, if their sum is less than or equal to 21, return their sum.
# If their sum exceeds 21 and there's an eleven, reduce the total sum by 10. Finally, if the sum (even after adjustment) exceeds 21, return 'BUST'
def blackjack(a,b,c):
    total = sum((a,b,c))
    if total > 21 and 11 in (a,b,c):
        total -= 10
    else:
        pass
    if total > 21:
        total = 'BUST'
    else:
        pass
    return total
print(blackjack(5,6,7), blackjack(9,9,9), blackjack(9,9,11))

# 10. SUMMER OF '69: Return the sum of the numbers in the array, except ignore sections of numbers starting with a 6 and extending to the next 9
# (every 6 will be followed by at least one 9). Return 0 for no numbers.
def summer_69(arr):
    skip = False
    sum = 0
    for num in arr:
        if num == 6:
            skip = True
        elif num == 9:
            skip = False
        elif skip == False:
            sum += num
        else:
            pass
    return sum
print(summer_69([1, 3, 5]), summer_69([4, 5, 6, 7, 8, 9]), summer_69([2, 1, 6, 9, 11]))

# 11. SPY GAME: Write a function that takes in a list of integers and returns True if it contains 007 in order
def spy_game(nums):
    code = [0,0,7,'x']
    for num in nums:
        if code[0] == num:
            code.pop(0)
    return len(code) == 1
print(spy_game([1,2,4,0,0,7,5]), spy_game([1,0,2,4,0,5,7]), spy_game([1,7,2,0,4,5,0]))

# 12. COUNT PRIMES: Write a function that returns the number of prime numbers that exist up to and including a given number
def count_primes(num):
    primes = [2]
    if num < 2:
        return 0
    x = 3
    while x <= num:
        for y in primes:
            if x % y == 0:
                break
        else:
            primes.append(x)
        x += 2
    return {'Length':len(primes), 'Data':primes}
primes_100 = count_primes(100)
print(primes_100['Length'], primes_100['Data'])

# 13. PRINT BIG: Write a function that takes in a single letter, and returns a 5x5 representation of that letter
def print_big(letter):
    row_patterns = {1:'  *  ',2:' * * ',3:'*   *',4:'*****',5:'**** ',6:'   * ',7:' *   ',8:'*   * ',9:'*    '}
    alphabet = {'A':[1,2,4,3,3],'B':[5,3,5,3,5],'C':[4,9,9,9,4],'D':[5,3,3,3,5],'E':[4,9,4,9,4]}
    for pattern in alphabet[letter.upper()]:
        print(row_patterns[pattern])
print_big('a')
