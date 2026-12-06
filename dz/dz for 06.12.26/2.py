number1 = 3
number2 = 2
Step = 1

number1 = int(input("Введите 1 число: "))

number2 = int(input("Введите 2 число: "))

Step = int(input("Введите шаг: "))

if number1<number2:
    print("Введите 2 число, меньше  первого")

while number1>=number2:
    print(number1)
    number1-=Step
