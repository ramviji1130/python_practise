
def fibonacci_ser(num):
    a = 0
    b = 1
    for i in range(num):
        print(a)
        a, b = b, a + b

num = int(input("Enter the Number : "))
fibonacci_ser(num)