import random

answer = "y"

while answer == "y":

    comp_number = 0
    user_number = 0

    count_tries = 0
    max_count_tries = 0

    left_side = 0
    right_side = 0

    dificulty_level = 0

    is_correct_input = False

    while is_correct_input == False:
        try:
            dificulty_level = int(input("Введите уровень сложности от 1 до 3: "))

            if dificulty_level >= 1 and dificulty_level <= 3:
                is_correct_input = True
            else:
                print("Ошибка ввода. Уровень сложности должен быть от 1 до 3")
        except:
            print("Ошибка ввода. Ты ввел не число.")

    if dificulty_level == 1:
        left_side = 1
        right_side = 10
        max_count_tries = 7
    elif dificulty_level == 2:
        left_side = 1
        right_side = 100
        max_count_tries = 13
    elif dificulty_level == 3:
        left_side = 1
        right_side = 1000
        max_count_tries = 20

    comp_number = random.randint(left_side, right_side)
    print(f"Я загадал число от {left_side} до {right_side}. Попробуй отгадай.")
    print(f"У тебя {max_count_tries} попыток")
    print()

    while user_number != comp_number and count_tries < max_count_tries:

        count_tries += 1

        is_correct_input = False

        while is_correct_input == False:
            try:
                user_number = int(input(F"Попытка № {count_tries}. Введи число от {left_side} до {right_side}: "))

                if user_number >= left_side and dificulty_level <= right_side:
                    is_correct_input = True
                
                else:
                    print(f"Ошибка ввода. Твоё число должно быть равно от {left_side} до {right_side}")
            except:
                    print("Ошибка ввода. Ты ввел не число.")    

        if user_number > comp_number:
            print("Введи число поменьше")
            right_side = user_number - 1
        
        elif user_number < comp_number:
            print("Введи побольше")
            left_side = user_number + 1

    print("Поздравляю ты угадал!")
    print(f"На отгадыванье ты затратил {count_tries} попыток")

    if user_number == comp_number:
        if count_tries >= 1 and count_tries <=5:
            print("Твоя оценка - гений")
        elif count_tries >= 6 and count_tries <= 10:
            print("Твоя оценка - профи")
        elif count_tries >= 11 and count_tries <= 15:
            print("Твоя оценка - среднячок")
        else:
            print("Твоя оценка - лузер")
    else:
        print("ты проиграл - твои попытки кончились")

    print()
    print()
    print()

    answer = input("Хотите ещё раз? (y/n)")
