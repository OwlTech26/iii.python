test_file = open("00-basics/test.txt", "r")
txt = test_file.read()
print(txt)
print(test_file.read())
test_file.seek(0)
print(test_file.read())
test_file.seek(0)
txt = test_file.readlines()
print(txt[0].replace('\n', '') + " --> " + txt[1])
test_file.close()

test_file = open("00-basics/test.txt", "a+")
test_file.write("This is a new line.\n")
test_file.seek(0)
print(test_file.read())
test_file.close()

for idx, line in enumerate(open('00-basics/test.txt')):
    print(str(idx) + ". " + line)
