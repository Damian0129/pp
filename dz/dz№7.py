N = 0
A = 0

correct_numbers = 0
correct_ping = False

while correct_ping == False:
    try:
        N = int(input("Введите колличество натуральных чисел от 1 до 100 которое надо найти: "))

        if N >= 1 and N <= 100:
            correct_ping = True
        else:
            print("Ошиббка. Вы ввели неподходящее число")
    except:
        print("Ошибка. Вы ввели не число")

correct_ping = False

while correct_ping == False:
    try:
        A = int(input("Введите число меньше которого ответ не может быть, от 1 до 10000: "))

        if A >= 1 and A <= 10000:
            correct_ping = True
        else:
            print("Ошиббка. Вы ввели неподходящее число")
    except:
        print("Ошибка. Вы ввели не число")

current_number = A
current_number -= 1

while correct_numbers < N:

    current_number += 1
    if current_number % 4 == 0 or current_number % 7 ==0:
        correct_numbers += 1
        print(current_number)
