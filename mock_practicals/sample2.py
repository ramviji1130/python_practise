def primenum(num):
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime == True:
        print("the number is prime")
    else:
        print("the number is not prime")


primenum(11)


def palindrome_num(num):
    reverse = num[::-1]
    if reverse == num:
        print(f" this is palindrome")

palindrome_num("madam")

