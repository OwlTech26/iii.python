# 1. Use for, .split(), and if to create a Statement that will print out words that start with 's':
st = 'Print only the words that start with s in this sentence'
for word in st.split():
    if word[0] == 's':
        print(word)

# 2. Use range() to print all the even numbers from 0 to 10.
evens = list(range(0,11,2))
print(evens)

# 3. Use a List Comprehension to create a list of all numbers between 1 and 50 that are divisible by 3.
print([x for x in range(1,51) if x % 3 == 0])

# 4. Go through the string below and if the length of a word is even print "even!"
st = 'Print every word in this sentence that has an even number of letters'
for word in st.split():
    if len(word) % 2 != 0:
        print(word)

# 5. Write a program that prints the integers from 1 to 100. But for multiples of three print "Fizz" instead of the number,
# and for the multiples of five print "Buzz". For numbers which are multiples of both three and five print "FizzBuzz"
for num in range(1,100):
    if num % 3 == 0 and num % 5 == 0:
        print("FizzBuzz")
    elif num % 3 == 0:
        print("Fizz")
    elif num % 5 == 0:
        print("Buzz")
    else:
        print(num)

# 6. Use List Comprehension to create a list of the first letters of every word in the string below:
st = 'Create a list of the first letters of every word in this string'
print([word[0] for word in st.split()])

# 7. Get planet names of the Solar System
def get_planet_name(id):
    return {
        1: "Mercury",
        2: "Venus",
        3: "Earth",
        4: "Mars",
        5: "Jupiter",
        6: "Saturn",
        7: "Uranus", 
        8: "Neptune"
    }.get(id, "None")

for i in range(1,10):
    print('{}: {}' .format(i, get_planet_name(i)))