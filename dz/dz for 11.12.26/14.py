start_number = 0
end_number = 0
minutes = 0

start_number = int(input("Введите начальный заряд: "))
end_number = int(input("Введите необходимый заряд: "))

while start_number<end_number:
    minutes+=1
    start_number*=2

print(f"{minutes} {start_number}")