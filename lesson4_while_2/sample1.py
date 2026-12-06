a = 1
b = 100

i = b

sum = 0

step = 7

while i >= a:
    if i % 2 == 0:
        sum += i
    
    i -= step

print(f"Сумма четных чисел от {a} до {b}: {sum}")