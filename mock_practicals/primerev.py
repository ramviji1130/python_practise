


number = int(input("Enter a number: "))
list = []
for num in range(2,number):
    isprime = True
    for i in range(2,int(num ** 0.5)+1):
        if num % i == 0:
            isprime = False
            break

    if isprime:
        list.append(num)

print(list)