#using slicing
def palindrome_value(value):
    try:
        reverse = value[::-1]
        if value == reverse:
            print(f"The value {value} is Palindrome")
        else:
            print(f"The value {value} is not Palindrome")
    except Exception as e:
        print(e)

values = input("Enter the Number : ")
palindrome_value(values)

# using for loop
def palindrome_2(value):
    reverse = ""
    for char in value:
        reverse = char + reverse
    if value == reverse:
        print(f"The value {value} is Palindrome")
    else:
        print(f"The value {value} is not Palindrome")
value = input("Enter the Number : ")
palindrome_2(value)