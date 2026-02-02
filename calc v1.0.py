
x = float(input("type a number: "))
y = float(input("type another number: "))
proc = input("what process (+, -, *, /): ")

if proc == "+":
    print(x + y)
elif proc == "-":
    print(x - y)
elif proc == "*":
    print(x * y)
elif proc == "/":
    print(x / y)
else:
    print("invalid operator")
