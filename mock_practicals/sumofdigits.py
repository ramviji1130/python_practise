
def digits_summation(number):
    try:
        total = 0
        for digit in number:
            total += int(digit)
        print(total)
    except Exception as e:
        print(e)

num = input("Enter the Number : ")
digits_summation(num)
