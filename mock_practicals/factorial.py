def factorial_num(num):
    result = 1
    if num == 0:
        print("The factorial of", num, "is 1")
    elif num < 0:
        print("The factorial of", num, "is 0")
    else:
        for i in range(1,num+1):
            result *= i
        print(f"The factorial of {num} is {result}")

number = int(input("Enter the Number : "))
factorial_num(number)
