A = 0
B = 0
minutes = 0

A = int(input("Введите начальный заряд: "))
B = int(input("Введите необходимый заряд: "))

while A<B:
    minutes+=1
    A*=2

print(f"{minutes} {A}")