# list comprehension

'''

syntax [expression (do this) for value iterable if condition]

doubles = []

for x in range(1, 11):
    doubles.append(x * 2)

'''


doubles = [x * 2 for x in range(1, 11) if x % 2 == 0]

doubles = [x / 2 for x in doubles]


print(doubles)