import my_module

try:
    result1 = my_module.add(1,2)
    print(result1)
    result2 = my_module.sub(2026,1983)
    print(result2)
    result3 = my_module.mul(1,2)
    print(result3)

    result4 = my_module.div(1,0)
    print(result4)

    file = open("file.txt", "r")
    print(file.read())

    result5 = my_module.pow(3,2)
    print(result5)

except FileNotFoundError:
    print("File not found")
except ZeroDivisionError:
    print("Cannot the numer divide by zero")
finally:
    print("Closing the program")

