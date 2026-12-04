a = 1
b = 100

i = a

sum = 0

while i <= b:
    if i%2 == 0:
        sum += i

    i += 1

print(f"Семма чётных чисел от {a} до {b} = {sum}")
