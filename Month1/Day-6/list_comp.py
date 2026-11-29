''' nums = [1,2,3,4,5]

squares = []

for num in nums:
    squares.append(num * num)

print(squares) '''

nums = [1, 2, 3, 4, 5]

squares = [num * num for num in nums]

print(squares)