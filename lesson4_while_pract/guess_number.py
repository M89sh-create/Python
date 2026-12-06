import random

comp_number = 0
user_number = 0

count_tries = 0

left_side = 0
right_side = 0

difficult_level = 0

is_correct_input = False

while is_correct_input == False:
    try:
        difficult_level = int(input("Введи уровень сложности от 1 до 3: "))

        if difficult_level >= 1 and difficult_level <= 3:
            is_correct_input = True
        else:
            print("Ошибка ввода. Уровень сложности должен быть от 1 до 3")
    except:
        print("Ошибка ввода. Ты ввел не число")

if difficult_level==1:
    left_side = 1
    right_side = 10
elif difficult_level==2:
    left_side = 1
    right_side = 100
elif difficult_level==3:
    left_side = 1
    right_side = 1000

comp_number = random.randint(left_side, right_side)
print(f"Я загадал число от {left_side} до {right_side}, попробуй отгадать")
print()

while user_number != comp_number:
    
    is_correct_input = False

    while is_correct_input == False:
        try:
            user_number = int(input(f"Введи число от {left_side} до {right_side}: "))

            if user_number >= left_side and user_number <= right_side:
                is_correct_input = True
            else:
                print(f"Ошибка ввода. Пользовательское число должно быть от {left_side} до {right_side}")
        except:
            print("Ошибка ввода. Ты ввел не число")

    count_tries += 1

    if user_number > comp_number:
        print("Введите поменьше")
        right_side = user_number - 1
    elif user_number < comp_number:
        print("Введите побольше")
        left_side = user_number + 1

print("Поздравляю ты угадал!!")
print(f"На отгадывание ты затратил {count_tries} попыток")

if count_tries>=1 and count_tries<=5:
    print("Твоя оценка - гений")
elif count_tries>=6 and count_tries<=10:
    print("Твоя оценка - профи")
elif count_tries>=11 and count_tries<=15:
    print("Твоя оценка - среднячок")
else:
    print("Тебе надо тренироваться лучше")