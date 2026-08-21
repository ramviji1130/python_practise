num = int(input("Enter the number : "))
if num <= 1:
    print(f"The number {num} is not a prime number")
else:
    for i in range(2,num):
        if num % i == 0:
            print(f"The number {num} is not a prime number")
            break
    else:
        print(f"The number {num} is a prime number" )

# display the list of primenumbers
num1 = int(input("How many prime numbers you want to be display : "))
#count = 0
list = []
list1 = []
for num in range(2,num1):
    isprime = True
    for i in range(2,int(num ** 0.5)+1):
        if num % i == 0:
            isprime = False
            break
    if isprime:
        list.append(num)
       #print(f"The number {num} is a prime number")
        #count += 1
print(list)
print(list1)







