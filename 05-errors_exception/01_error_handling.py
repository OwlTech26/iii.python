def add(n1, n2):
    try:
        result = n1 + n2
    except:
        print("Input Error.")
    else:
        print("Addition Success!")
        print(result)

add(10, 20)

def test_write(file_path, data):
    try:
        f = open(file_path, 'w')
        f.write(data)
    except TypeError:
        print("TypeError")
    except OSError:
        print("OSError")
    except:
        print("Error Placeholder.")
    finally:
        print("Always run.")

test_write('05-errors_exception/testfile.log', 'TestData')

def get_int():
    try:
        result = int(input("Give an integer: "))
        print(result)
    except:
        print("The input is not an integer.")
    else:
        print("OKKEEEE!")
    finally:
        print("End of error handling.")


get_int()
