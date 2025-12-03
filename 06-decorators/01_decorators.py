def hello():
    print("Hello!")

greet = hello
hello()
del hello
#hello()
greet()

def hallo_hallo(name="Batur"):
    print(f"Hallo {name}!")

    def greetings():
        return "\t Greetings!"

    def welcome():
        return "\t Welcome!"
    
    if name == "Batur":
        return greetings
    else:
        return welcome
    
func_hello = hallo_hallo()
func_hello()

# Passing function as an argument
def run_function(func_arg):
    print("Executing function...")
    print(func_arg())

run_function(hallo_hallo("Zsóti"))

def new_decorator(original_func):
    def wrap_func():
        print('---Some extra code, before the original function.---')
        original_func()
        print('---Some extra code, after the original function.---')

    return wrap_func

@new_decorator
def func_needs_decorator():
    print("I want to be decorated!")

func_needs_decorator()