count_days = 0
i = 0
current_temp = 0

current_streak_count = 0
max_streak_count = 0

count_days = int(input("Введите кол-во дней наблюдения: "))

while i < count_days:
    current_temp = int(input("Введите температуру текущего дня: "))

    if current_temp > 0:
        current_streak_count += 1
    else:
        if current_streak_count > max_streak_count:
            max_streak_count = current_streak_count

        current_streak_count = 0

    i += 1

if current_streak_count > max_streak_count:
    max_streak_count = current_streak_count

print(f"Максимальная длина ципочки тёплых дней = {max_streak_count}")
