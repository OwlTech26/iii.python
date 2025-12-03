# Integers, Floating point, Boolean
x = 7
y = 5
res = x / y
print("1. {} / {} = {}".format(x, y, res))
print("2. {x} / {y} = {res}".format(x=x, y=y, res=res))
print('3. %d / %d = %2.3f' % (x, y, res))
trg_point = True
start_trg = None # Placeholder
print("Triggered." if trg_point  else "Idle.") # Ternary operator '? :'
print("Initial." if start_trg == None else "Determined.")
start_trg = False
print("Initial." if start_trg == None else "Determined.")

# Strings
text = "This is a beginninng of a beautiful friendship."
print(text + " Length: " + str(len(text)))
print(text[2:] + ", " + text[:7])
print(text[::2] + "\n" + text[::-1])
print(text.upper())
text = text[:8] + "Sparta!"
print(text)

# Lists
sample_list = ['This is Sparta!', 23, 100.232, 'o']
print(len(sample_list))
sample_list += ["-Batur System-"]
print(sample_list)
sample_list *= 2 # Make the list double
print(sample_list)
new_list = [1, 2, 3]
new_list.append("This is a new list")
print(new_list)
new_list.pop(len(new_list)-1)
print(new_list)
results = [2, 6, 3, 9, 7, 1]
results.reverse()
print(results)
results.sort()
print(results)
results.sort(reverse=True)
print(results)
row_1=[1,2,3]
row_2=[4,5,6]
row_3=[7,8,9]
matrix = [row_1,row_2,row_3]
print(matrix)
col_1 = [row[0] for row in matrix] # Build a list comprehension by deconstructing a for loop within a []
print(col_1)

# Dictionaries
sample_dict = {}
sample_dict['animal'] = 'dog'
sample_dict['color'] = 'black'
sample_dict['age'] = 4
print(sample_dict)
basic_dict = {'key1':1,'key2':2,'key3':3}
print(basic_dict.keys())
print(basic_dict.values())
print(basic_dict.items())

# Tuples: very similar to lists, however, unlike lists they are immutable meaning they can not be changed.
sample_tuple = (1,2,3,'one')
print(sample_tuple)
print(sample_tuple.index('one'))
print(sample_tuple.count('one'))

# Sets: an unordered collection of unique elements.
sample_set = set()
sample_set.add(456)
sample_set.add(654)
sample_set.add(456)
print(sample_set)
days = set()
days.add('MONDAY')
days.add('FRIDAY')
days.add('MONDAY')
print(days)
list1 = [1,1,2,2,3,4,5,6,1,1] # Create a list with repeats
set_list1 = set(list1) # Create a set and remove the duplicates
print(set_list1)
