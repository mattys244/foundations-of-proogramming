###
# Prints some array elements
#
arr = [2, 3, 7, 5, 4]

print(arr)
print('Number of elements', len(arr))
print('First value', arr[0])
print('Second value', arr[1])
print('Last value', arr[-1])
print('Last but one value', arr[len(arr) - 2])
print('Sum of the first and last value', arr[0] + arr[-1])
print('Middle value', arr[len(arr) // 2])

# Loop through every element and print it on one line separated by a space
for value in arr:
    print(value, end=' ')
print()  # Moves the cursor to a new line cleanly at the end
