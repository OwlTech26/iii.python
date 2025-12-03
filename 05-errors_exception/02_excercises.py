# 1. Handle the exception thrown by the code below by using try and except blocks.
for i in ['a','b','c']:
    try:
        print(i**2)
    except TypeError:
        print("TypError")
    except:
        print("Error")


# 2. Handle the exception thrown by the code below by using try and except blocks. Then use a finally block to print 'All Done.'
x = 5
y = 0

try:
    z = x/y
except ZeroDivisionError:
    print("Can't divide by Zero!")
except:
    print("Error")
finally:
    print("All Done!")

# 3. Write a function that asks for an integer and prints the square of it. Use a while loop with a try, except, else block to account for incorrect inputs.
def ask():
    try:
        data = int(input("Input an integer: "))
    except:
        print("An error occurred! Please try again!")
    else:
        print(f"Thank you, your number squared is: {data**2}")

ask()