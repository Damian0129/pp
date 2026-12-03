a = int(input("Введите число меньше 500: "))

while a > 500:
    print("Ошибка")
    a = int(input("Введите число занаво:"))

answer_a = a
other_number = a

while other_number <= 500:
    other_number += 1
    answer_a += other_number
if other_number > 500:
    print(f"Сумма всех целых чисел от {a} до 500 = {answer_a}")
