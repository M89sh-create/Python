import math

number = -1

while number<0:
    number=int(input("Введите новое число: "))
    if number<0:
        print("Ошибка")

result = math.sqrt(number)

print(int(result))