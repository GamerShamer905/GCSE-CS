i = 1
number = int(input("Enter a number"))
while i <= number:
    if i % 3 == 0 and i % 4 == 0:
        print("Both")
    elif i % 3 == 0:
        print("Three")
    elif i % 4 == 0:
        print("Four")
    else:
        print(i)
    i = i + 1
    