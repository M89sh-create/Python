count=0
sum=0
is_run=True
while is_run == True:
    i = int(input("Введите число или 0 для конца счета: "))
    count+=1
    sum+=i
    if i==0:
        is_run=False
print(f"Количество чисел: {count-1}")
print(f"Сумма: {sum}")