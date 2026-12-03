number = 100
other_number = 100

while other_number <= 400:
    other_number += 1
    number += other_number
if other_number > 400:
    print(f"Сумма всех целых чисел от 100 до 500 = {number}")
