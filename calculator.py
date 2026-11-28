while True:
    a = int(input('a='))
    b = int(input('b='))
    c = input()
    if c == "+":
        print(a + b)
    elif c == "^":
        for i in range(b):
            a *= a
            print(a)
    elif c == "-":
        print(a - b)
    elif c == "*":
        print(a * b)
    elif c == "/" and b:
        print(a / b)
    else:
        print("На ноль делить нельзя")
    contin = int(input('Do you want to continue? Write 1 or 0 '))
    if not contin:
        break
        
