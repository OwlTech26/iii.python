# Counter
from collections import Counter

sample_list = [1,1,1,2,2,2,2,2,3,3]
print(Counter(sample_list))
sample_list = ['a','a',10,10,10]
print(Counter(sample_list))
sentence = "This is a beginning of a beautiful friendship."
print(Counter(sentence))
print(Counter(sentence.lower().split()))
letters = 'aaaaaaaabbbbbbcccccccccccccccdddeeefff'
c = Counter(letters)
print(c.most_common())
print(c.most_common(2))
print(list(c))


# Defualt dicitionary
from collections import defaultdict

d = defaultdict(lambda: 0) # default value if the key does not exists
d['correct'] = 100
print(d['correct'])
print(d['incorrect'])


# Named Tuple
from collections import namedtuple
Dog = namedtuple('Dog', ['age', 'breed', 'name'])
batur = Dog(age=5, breed='shepherd', name='Batur')
print(batur)
print(batur.age, batur[0], batur.breed, batur[1], batur.name, batur[2])