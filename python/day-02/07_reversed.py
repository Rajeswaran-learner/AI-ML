num = int(input("Enter a number: "))

reversed_num = 0

while num != 0:
    digit = int(num % 10) if num > 0 else -(-num % 10)
    reversed_num = reversed_num * 10 + digit
    num = int(num / 10)

print("Reversed number:", reversed_num)
