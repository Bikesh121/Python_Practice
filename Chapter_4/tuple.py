a = (22, 78.9, "Bikesh", True, 34, "Harry", 22, False)

print(a[2])
print(a[0:4])

# Count occurrences of an element
no = a.count(22)
print(no)

# Find the index of an element
i = a.index("Harry")
print(i)

t1 = (1, 2, 3)
t2 = (4, 5, 6)

# Concatenate two tuples
t3 = t1 + t2
print(t3)

# Repeat a tuple
repeated_tuple = t1 * 3
print(repeated_tuple)

# Check if an element exists in a tuple
print(2 in t1)
print(5 not in t2)
print(6 in t2)

numbers = (13, 7, 4, 12, 21, 18)

print("Original tuple: ", numbers)
print("Length of tuple: ", len(numbers))
print("Maximum value: ", max(numbers))
print("Minimum value: ", min(numbers))
print("Sorted tuple: ", sorted(numbers))
print("Sum of elements: ", sum(numbers))