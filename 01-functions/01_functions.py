def add_function(num1=3, num2=5):
    return num1 + num2
print (add_function())
result = add_function(4, 8)
print ("%d, %s" % (result, type(result)))

def check_even(num):
    return num % 2 == 0
print(check_even(256), check_even(255))

def check_even_list(num_list):
    res = []
    for num in num_list:
        if num % 2 == 0:
            res.append(num)
        else:
            pass
    return res
print(check_even_list([0,2,4,6,8]), check_even_list([1,3,5,7,9]))

# Unpacking Tuples
def employee_check(work_hrs):
    curr_max = 0
    stachanov = ''
    for name, hrs in work_hours:
        if hrs > curr_max:
            stachanov = name
            curr_max = hrs
        else:
            pass
    return (stachanov, curr_max)
work_hours = [('Abby',100), ('Billy',400), ('Cassie',800), ('Jane',900)]
print(employee_check(work_hours))

from random import shuffle

def shuffle_list(lst_in):
    shuffle(lst_in)
    return lst_in

shuffle_example = [1, 2, 3, 4, 5, 6, 7]
print(shuffle_list(shuffle_example))

def arg_func(*args): # args - arguments
    for item in args:
        print(item)
arg_func(4,5,6,7)

def kwarg_func(**kwargs): # kwargs - keyword arguments
    if 'fruit' in kwargs:
        print("Your fruit of choice is {}".format(kwargs['fruit']))
    else:
        print("I don't have any fruits.")
kwarg_func(fruit='apple', veggie='lettuce')

def combined(*args, **kwargs):
    print(args)
    print(kwargs)
combined(1,2,3,4,fruit='banana', veggie='lense')



