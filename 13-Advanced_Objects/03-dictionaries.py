### Dictionary Comprehensions ###

# Just like List Comprehensions, Dictionary Data Types also support their own version of comprehension for quick creation.
# It is not as commonly used as List Comprehensions, but the syntax is:
print({x:x**2 for x in range(10)})
# One of the reasons it is not as common is the difficulty in structuring key names that are not based off the values.

# Iteration over keys, values, and items: Dictionaries can be iterated over using the keys(), values() and items() methods. For example:
d = {'k1':1,'k2':2}
for k in d.keys():
    print(k)

for v in d.values():
    print(v)

for item in d.items():
    print(item)
('k1', 1)
('k2', 2)

# Viewing keys, values and items: By themselves the keys(), values() and items() methods return a dictionary view object.
# This is not a separate list of items. Instead, the view is always tied to the original dictionary.
key_view = d.keys()
print(key_view)
d['k3'] = 3
print(d)
print(key_view)