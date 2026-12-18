count_watermellons = 0
watermellons = []
count_watermellons = int(input("Введите число арбузов: "))

for _ in range(count_watermellons):
    current_mellon = int(input("Введите вес текущего арбуза: "))

    watermellons.append(current_mellon)

print(watermellons)

min_vallue = watermellons[0]   
max_vallue = watermellons[0]

for item in watermellons:
    if item < min_vallue:
            min_vallue = item

    if item > max_vallue:
            max_vallue = item

print(f"минимальное значение = {min_vallue}")

print(f"максиальное значение = {max_vallue}")