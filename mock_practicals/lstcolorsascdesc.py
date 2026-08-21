
list =  ["Red", "Blue", "Green", "Yellow", "Black"]

print("\n")
#ascending Order
list.sort()
print(f"The colors in ascending Order : {list}")
print("\n\n")
list.sort(reverse=True)
print(f"The colors in descending Order : {list}")

print("\n\n")
#using sorted()

Ascending = sorted(list)
print(f"The colors in ascending Order : {Ascending}")
print("\n\n")
Descending = sorted(list, reverse=True)
print(f"The colors in descending Order : {Descending}")