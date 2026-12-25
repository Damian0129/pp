import random

count_elems = 10
array= []

for _ in range(count_elems):
    array.append(random. randint(0, 100))

print(array)

is_sort = False
temp = 0
offset = 0

while is_sort == False:
    is_sort = True

    for i in range(0, len(array) - 1 - offset):
        if array[i+1] < array [i]:
            temp = array[i]
            array[i] = array[i + 1]
            array[i + 1] = temp

            is_sort = False

    offset += 1

print(array)