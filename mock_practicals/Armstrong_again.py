def armstrong(num):
    digits = len(str(num))
    total = 0
    for digit in str(num):
        total += int(digit) ** digits

    if total == num:
        print(f"the number {num} is armstrong")
    else:
        print(f"the number {num} is not armstrong")

number = int(input("Enter the number: "))
armstrong(number)