def revString(string):
    try:
        reverse = ''
        for char in string:
            reverse = char + reverse
        print(reverse)

    except Exception as e:
        print(e)

revString("python")

def revString1(string):
    return string[::-1]

print(revString1("Hello world"))

