number1 = 0
number2 = 0

sum = 0
square = 0


number1 = int(input("Введите 1 число: "))
number2 = int(input("Введите 2 число: "))

if number1>number2:
    print("Введите 1 число, меньше  второго")

while number1<=number2:
    square = number1 **2
    sum += square
    number1 += 1
print(sum)