count = 0
sum = 0
i = 0
while i >= 0:
    i = int(input("Введите число: "))
    if i >= 0:
        count += 1
        sum += i
print(f"Среднее арифметическое: {sum/count:.2f}")