current_elem = 0

count_elems = 0
min_elem = 0
min_elem_number = 0

count_elems = int(input("Введите кол-во элементов в последовательности: "))
i = 0

while i < count_elems:
    i += 1

    current_elem = int(input("Введите текущий элемент последовательности: "))

    if i == 1:
         min_elem = current_elem
         min_elem_number = i
    else:
        if current_elem < min_elem:
            min_elem = current_elem
            min_elem_number = i

print(f"минимальный елемент = {min_elem} его порядковый номер =  {min_elem_number}")
