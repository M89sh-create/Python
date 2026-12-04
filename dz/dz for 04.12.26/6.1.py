count = 0
sum = 0
i = -1
while i != 0:
    i = int(input("Введите число или 0 для конца счета: "))
    if i != 0:
        count += 1
        sum += i

print(f"Количество чисел: {count}")
print(f"Сумма: {sum}")