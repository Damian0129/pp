current_elem = 0

count_elems = 0
min_elem = 0
min_elem_number = 0

while current_elem>=0:
    current_elem = int(input("Введите текущий элемент последовательности (-1 это закончить вывод): "))

    if current_elem >=0:
        count_elems += 1

        if count_elems == 1:
            min_elem = current_elem
            min_elem_number = count_elems
        else:
            if current_elem<min_elem:
                min_elem = current_elem
                min_elem_number = count_elems

print(f"минимальный елемент = {min_elem} его порядковый номер =  {min_elem_number}")
