a = int(input("Enter the num1: "))
b = int(input("Enter the num2: "))
c = int(input("Enter the num2: "))
if a>b and a>c:
    print(f"{a} is largest")
elif b>c and b>a:
    print(f"{b} is largest")
else:
    print(f"{c} is largest")
