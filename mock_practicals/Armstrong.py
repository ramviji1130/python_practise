def armstrong_value(num):
    digits = len(str(num))
    # print(digits)
    total = 0
    for digit in str(num):
        total += int(digit) ** digits

    if total == num:
        print(f"The number {num} is Armstrong")
    else:
        print(f"The number {num} is not Armstrong")


number = int(input("Enter the Number : "))
armstrong_value(number)

