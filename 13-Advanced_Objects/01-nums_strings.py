### 1. Numbers ###
print(hex(12), bin(12))
print(2**4, pow(2,4))
print(pow(2,4,3)) # pow(2,4) % 3


### 2. Strings ###
# Strings are immutable. None of the above methods change the string in place, they only return modified copies of the original string.
s = "Hello from OwlTech!"
print(s.capitalize())
print(s.upper())
print(s.lower())
'hello world'
s = s.upper() #To change a string requires reassignment:
print(s)
'HELLO WORLD'

# Location and Counting
print(s.count('o')) # returns the number of occurrences, without overlap
print(s.find('o')) # returns the starting index position of the first occurence

#Formatting
#The center() method allows you to place your string 'centered' between a provided string with a certain length. Personally, I've never actually used this in code as it seems pretty esoteric...
print(s.center(20,'z'))
# The expandtabs() method will expand tab notations \t into spaces:
print('hello\thi'.expandtabs())
# is check methods: These various methods below check if the string is some case. Let's explore them:
s = 'hello'
print(s.isalnum()) # isalnum() will return True if all characters in s are alphanumeric
print(s.isalpha()) # isalpha() will return True if all characters in s are alphabetic
print(s.islower()) # islower() will return True if all cased characters in s are lowercase and there is at least one cased character in s, False otherwise.
print(s.isspace()) # isspace() will return True if all characters in s are whitespace.
print(s.istitle()) # istitle() will return True if s is a title cased string and there is at least one character in s, i.e. uppercase characters may only follow uncased characters and lowercase characters only cased ones. It returns False otherwise.
print(s.isupper()) # isupper() will return True if all cased characters in s are uppercase and there is at least one cased character in s, False otherwise.
# Another method is endswith() which is essentially the same as a boolean check on s[-1]
print(s.endswith('o'))

# Built-in Reg. Expressions: Strings have some built-in methods that can resemble regular expression operations. We can use split() to split the string at a certain element and return a list of the results. We can use partition() to return a tuple that includes the first occurrence of the separator sandwiched between the first half and the end half.
print(s.split('e'))
print(s.partition('l'))
