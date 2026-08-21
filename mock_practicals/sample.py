
# using slicing in a function
def reverse_string(text):
    return text[::-1]

result = reverse_string('Python- AI')
print(result)

# without slicing

def rev_string(text):
    result = ''
    for char in text:
        result = char+result
    return result

print(rev_string('IA - nohtyp'))
