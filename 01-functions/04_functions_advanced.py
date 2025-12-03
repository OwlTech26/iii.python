# Mapping
def square(num):
    return num**2
print(square(2))
data = [2,5,9,6,7]
for item in map(square, data):
    print(item)
data_sqr = list(map(square, data))
print(data_sqr)

def splicer(str_in):
    if len(str_in)%2 == 0:
        return 'EVEN'
    else:
        return str_in[0]
names = ['Andy', 'Eve', 'Sally']
names_splicer = list(map(splicer, names))
print(names_splicer)

# Filtering
def check_even(num):
    return num % 2 == 0
num_data = [1,2,3,4,5,6]
even_data = list(filter(check_even, num_data)) # filtering based on logical functions
print(even_data)

# Lambda Expression
print(list(map(lambda num:num**2, data)))
print(list(filter(lambda num:num%2==0, num_data)))
print(list(map(lambda x:x[0], names)))
print(list(map(lambda x:x[::-1], names)))

# Nested Statements and Scope
name = 'John'
def greet():
    global name
    print(f'Who is {name}?')
    name = 'Sammy'
    def hello():
        print("Hello " + name)
    hello()
greet()