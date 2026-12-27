n = int(input("Enter the number: "))

if n==0:
    count = 1

else:
    count = 0
    while n!=0:
        n = int(n/10)
        count+=1

print("number of digits : ",count)
