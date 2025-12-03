text = "The agent's phone number is 408-555-1234. Call soon!"
print("phone" in text)

import re

pattern = "phone"
match = re.search(pattern, text)
print(match)
print(match.span(), match.start(), match.end())

text = "Will you call my phone one or phone two?"
matches = re.findall("phone", text)
print(matches, len(matches))
for match in re.finditer("phone", text):
    print(match, match.group())

### Patterns ###
# Character	Description	        Example Pattern Code	Exammple Match
# \d	    A digit	            file_\d\d	            file_25
# \w	    Alphanumeric	    \w-\w\w\w	            A-b_1
# \s	    White space	        a\sb\sc	                a b c
# \D	    A non digit	        \D\D\D	                ABC
# \W	    Non-alphanumeric	\W\W\W\W\W	            *-+=)
# \S	    Non-whitespace  	\S\S\S\S	            Yoyo

### Quantifiers ###
# Character	Description	            Example Pattern Code	Exammple Match
# +	    Occurs one or more times	Version \w-\w+	        Version A-b1_1
# {3}	Occurs exactly 3 times	    \D{3}	                abc
# {2,4}	Occurs 2 to 4 times	        \d{2,4}	                123
# {3,}	Occurs 3 or more	        \w{3,}	                anycharacters
# \*	Occurs zero or more times	A\*B\*C*	            AAACC
# ?	    Once or none	            plurals?	            plural
text = "The agent's phone number is 408-555-1234. Call soon!"
pattern = r'\d\d\d-\d{3}-\d{4}'
phone = re.search(pattern, text)
print(phone.group())

### Group ###
pattern = re.compile(r'(\d{3})-(\d{3})-(\d{4})')
phone = re.search(pattern, text)
print(phone.group(1), phone.group(2), phone.group(3))

### Additional Regex Syntax ###
# Or operator |
re.search(r"man|woman","This man was here.")     
re.search(r"man|woman","This woman was here.")
# The Wildcard Character
print(re.findall(r".at","The cat in the hat sat here."))
print(re.findall(r".at","The bat went splat"))
print(re.findall(r"...at","The bat went splat"))
print(re.findall(r'\S+at',"The bat went splat"))

### Starts with and Ends With ###
print(re.findall(r'\d$','This ends with a number 2'))  # Ends with a number
print(re.findall(r'^\d','1 is the loneliest number.')) # Starts with a number

### Exclusion ###
phrase = "there are 3 numbers 34 inside 5 this sentence."
print(re.findall(r'[^\d]',phrase))
print(re.findall(r'[^\d]+',phrase))
test_phrase = 'This is a string! But it has punctuation. How can we remove it?'
print(re.findall('[^!.? ]+',test_phrase))
clean = ' '.join(re.findall('[^!.? ]+',test_phrase))
print(clean)

### Brackets for Grouping ###
text = 'Only find the hypen-words in this sentence. But you do not know how long-ish they are'
print(re.findall(r'[\w]+-[\w]+',text))

### Parenthesis for Multiple Options ###
# Find words that start with cat and end with one of these options: 'fish','nap', or 'claw'
text = 'Hello, would you like some catfish?'
texttwo = "Hello, would you like to take a catnap?"
textthree = "Hello, have you seen this caterpillar?"
print(re.search(r'cat(fish|nap|claw)',text))
print(re.search(r'cat(fish|nap|claw)',texttwo))
# None returned
print(re.search(r'cat(fish|nap|claw)',textthree))