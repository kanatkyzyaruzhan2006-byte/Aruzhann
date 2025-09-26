# 1
numbers = [1, -2, 3, 4, -5, 6, 7, -8, 9, 10]
positives = []
for n in numbers:
    if n > 0:
        positives.append(n * n)
average = sum(positives) / len(positives)
print("Орташа квадраттық мән:", average)

#2
matrix = [
    [1, 6, 3, 4],
    [5, 2, 8, 7],
    [9, 4, 3, 6],
    [2, 1, 5, 0]
]
total = 0
for row in matrix:
    for value in row:
        if value < 5:
            total += value
print("5-тен кіші элементтердің қосындысы:", total)

#3
A = [1, -2, 3, 4, -5, 6, 7, -8, 9, 10]
positive_elements = [x for x in A if x > 0]
squares = [x**2 for x in positive_elements]
average = sum(squares) / len(squares)
print(average)

#4
matrix = [
    [1, 6, 3, 4],
    [5, 2, 8, 7],
    [9, 4, 3, 6],
    [2, 1, 5, 0]
]

less_than_5 = []
for row in matrix:
    for value in row:
        if value < 5:
            less_than_5.append(value)

total = sum(less_than_5)
print("5-тен кіші элементтердің қосындысы:", total)