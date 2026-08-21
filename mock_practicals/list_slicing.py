numbers = [10,20,30,40,50]

print(numbers[1:3])
print(numbers[:3])
print(numbers[::-2])


def evennum(num):
    if num % 2 == 0:
        return True
    else:
        return False

print(evennum(10))

def IsVotingEli(age):
    if age >= 18:
        return True
    else:
        return False