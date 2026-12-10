N = 0

correct_ping = False


while correct_ping == False:
    try:
        N = int(input("Введите колличество сигналов от 1 до 100: "))

        if N >= 1 and N <= 100:
            correct_ping = True
        else:
            print("Вы ввели неподходящее число")
    except:
        print("Вы ввели не число")

while N >= 1:
    print("PING")
    N -= 1
