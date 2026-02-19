# 1 - Проверка пароля на корректность
# 2 - Нахождения треугольника с помощью сторон и его тип
# 3 - Проверка високосного года
# 4 - Задача на ход коня в нужную клетку в шахматах
# 5 - Определение цвета двух клеток шахматной доски
# 6 - Четверть и ось координатной доски
# 7 - Определить корректность даты, какой день или праздник
# 8 - Римские цифры в арабские
# 9 - Анализ результатов медицинского обследования
print("Наши задачи:\n"
        "1 - Проверка пароля на корректность\n"
        "2 - Нахождения треугольника с помощью сторон и его тип\n"
        "3 - Проверка високосного года\n"
        "4 - Задача на ход коня в нужную клетку в шахматах\n"
        "5 - Определение цвета двух клеток шахматной доски\n"
        "6 - Четверть и ось координатной доски\n"
        "7 - Определить корректность даты, какой день или праздник\n"
        "8 - Римские цифры в арабские\n"
        "9 - Анализ результатов медицинского обследования")
chosen_task = input("Выберете число: ")
if chosen_task == "1":
    login = input("Введите логин: ")
    parole = input("Введите пароль: ")
    if (len(parole) >= 8 and login != parole
            and not parole.isdigit() and not parole.isalpha()
            and not parole.isalnum()):
        print("Пароль верный")
    else:
        print("Пароль неверный")
elif chosen_task == "2":
    a = input("Введите длину первой стороны: ")
    b= input("Введите длину второй стороны: ")
    c = input("Введите длину третьей стороны: ")
    if a.isdigit() or ((a.count('.') == 1)
                                  and a.split('.')[0].isdigit()
                                  and a.split('.')[1].isdigit()):
        first_number = float(a)
        if b.isdigit() or ((b.count('.') == 1)
                                       and b.split('.')[0].isdigit()
                                       and b.split('.')[1].isdigit()):
            second_number = float(b)
            if c.isdigit() or ((c.count('.') == 1)
                               and c.split('.')[0].isdigit()
                               and c.split('.')[1].isdigit()):
                third_number = float(c)
                if (first_number + second_number > third_number
                        and first_number + third_number > second_number
                        and second_number + third_number > first_number):
                    print("Треугольник существует")
                    if a==b==c:
                        print("Равносторонний треугольник")
                    elif a==b or a==c:
                        print("Равнобедренный треугольник")
                    else:
                        print("Разносторонний треугольник")
                else:
                    print("Нет такого треугольника")
elif chosen_task == "3":
    year = input("Введите год: ")
    if year.isdigit() :
        year = int(year)
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            print("Год високосный")
        else:
            print("Год не високосный")
    else:
        print("Введите корректное число")
elif chosen_task == "4":
    x1 = input("Введите первую координату x1 (от 1 до 8): ")
    y1 = input("Введите вторую координату y1 (от 1 до 8): ")
    x2 = input("Введите третью координату x2 (от 1 до 8): ")
    y2 = input("Введите четвертую координату y2 (от 1 до 8): ")
    if x1.isdigit() and y1.isdigit() and x2.isdigit() and y2.isdigit() :
        x1 = int(x1)
        x2 = int(x2)
        y1 = int(y1)
        y2 = int(y2)
        if 1 <= x1 <= 8 and 1 <= y1 <= 8 and 1 <= x2 <= 8 and 1 <= y2 <= 8:
            dx = abs(x1 - x2)
            dy = abs(y1 - y2)
            if (dx == 1 and dy == 2) or (dx == 2 and dy == 1) :
                print("Конь смог попасть с одной клетки на другую")
            else:
                print("Конь не смог попасть с одной клетки на другую")
        else:
            print("Введите число от 1 до 8")
    else:
        print("Введите корректное число")
elif chosen_task == "5":
    x1 = input("Введите первую координату x1 (от 1 до 8): ")
    y1 = input("Введите вторую координату y1 (от 1 до 8): ")
    x2 = input("Введите третью координату x2 (от 1 до 8): ")
    y2 = input("Введите четвертую координату y2 (от 1 до 8): ")
    if x1.isdigit() and y1.isdigit() and x2.isdigit() and y2.isdigit():
        x1 = int(x1)
        x2 = int(x2)
        y1 = int(y1)
        y2 = int(y2)
        if 1 <= x1 <= 8 and 1 <= y1 <= 8 and 1 <= x2 <= 8 and 1 <= y2 <= 8:
            if (x1 + y1) % 2 == (x2 + y2) % 2:
                print("Клетки разного цвета")
            else:
                print("Клетки одного цвета")
        else:
            print("Введите число от 1 до 8")
    else:
        print("Введите корректное число")
elif chosen_task == "6":
    x = input("Введите координату точки (x): ")
    y = input("Введите координату точки (y): ")
    if x.isdigit() or ((x.count('.') == 1)
                       and x.split('.')[0].isdigit()
                       and x.split('.')[1].isdigit()):
        first_number = float(x)
        if y.isdigit() or ((y.count('.') == 1)
                           and y.split('.')[0].isdigit()
                           and y.split('.')[1].isdigit()):
            second_number = float(y)
            if first_number > 0:
                if second_number > 0:
                    print("Первая четверть")
                elif second_number < 0:
                    print("Четвертая четверть")
            elif first_number < 0:
                if second_number > 0:
                    print("Вторая четверть")
                elif second_number < 0:
                    print("Третья четверть")
            elif first_number == 0 and second_number == 0:
                print("Точка находится в координате (0,0)")
            else :
                print("Точка находится на оси")
        else:
            print("Ошибка: некорректное значение для y")
    else:
        print("Ошибка: некорректное значение для x")