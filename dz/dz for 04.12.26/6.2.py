count=0
sum=0
is_run=True
while is_run == True:
    i = int(input("Введите число: "))
    if i >= 0:
        count+=1
        sum+=i
    else:
        is_run=False
print(f"Среднее арифметическое: {sum/count:.2f}")