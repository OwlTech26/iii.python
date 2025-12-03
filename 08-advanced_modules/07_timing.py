def func_one(n):
    '''
    Given a number n, returns a list of string integers
    ['0','1','2',...'n]
    '''
    return [str(num) for num in range(n)]

def func_two(n):
    '''
    Given a number n, returns a list of string integers
    ['0','1','2',...'n]
    '''
    return list(map(str,range(n)))

print(func_one(10), func_two(10))

### 1. Timing Start and Stop ###
import time

start_time = time.time()
func_one(1000000)
res_func_1 = time.time() - start_time
start_time = time.time()
func_two(1000000)
res_func_2 = time.time() - start_time
print(res_func_1, res_func_2)


### 2. Timeit Module ###
import timeit

setup = '''
def func_one(n):
    return [str(num) for num in range(n)]
'''
stmt = 'func_one(100)'
print(timeit.timeit(stmt,setup,number=100000))
setup = '''
def func_two(n):
    return list(map(str,range(n)))
'''
stmt = 'func_two(100)'
print(timeit.timeit(stmt,setup,number=100000))