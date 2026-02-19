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
elif chosen_task == "7":
    day = input("Введите день: ")
    month = input("Введите месяц: ")
    year = input("Введите год: ")
    if day.isdigit() and month.isdigit() and year.isdigit():
        day = int(day)
        month = int(month)
        year = int(year)
        if month < 1 or month > 12:
            print("Некорректная дата: месяца не существует")
        if month == 1 or month == 3 or month == 5 or month == 7 or month == 8 or month == 10 or month == 12:
            if day < 1 or day > 31:
                print("Некорректная дата: в этом месяце 31 день")
        if month == 4 or month == 6 or month == 9 or month == 11:
            if day < 1 or day > 30:
                print("Некорректная дата: в этом месяце 30 дней")
        if month == 2:
            if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
                visokos = "да"
            else:
                visokos = "да"
            if visokos == "да":
                if day < 1 or day > 29:
                    print("Некорректная дата: в феврале високосного года 29 дней")
            else:
                if day < 1 or day > 28:
                    print("Некорректная дата: в феврале невисокосного года 28 дней")
        prazdnik = "no"
        if day == 1 and month == 1:
            print("Праздник: Новый год")
            prazdnik = "yes"
        elif day == 23 and month == 2:
            print("Праздник: День защитника Отечества")
            prazdnik = "yes"
        elif day == 8 and month == 3:
            print("Праздник: Международный женский день")
            prazdnik = "yes"
        elif (day == 1 or day == 2) and month == 5:
            print("Праздник: Праздник Весны и Труда")
            prazdnik = "yes"
        elif day == 9 and month == 5:
            print("Праздник: День Победы")
            prazdnik = "yes"
        elif day == 4 and month == 11:
            print("Праздник: День народного единства")
            prazdnik = "yes"
elif chosen_task == "8":
    rome = input("Введите римское число (I - XXXIX): ")
    arab = 0
    if rome[0] == 'X':
        arab = 10
    elif rome[0] == 'V' or rome[0] == 'I':
        arab = 0
    else:
        print("Ошибка: первый символ должен быть X, V или I")
    if len(rome) == 2:
        if rome[0] == 'X' and rome[1] == 'X':
            arab = 20
        elif rome[0] == 'X' and rome[1] == 'V':
            arab = 15
        elif rome[0] == 'X' and rome[1] == 'I':
            arab = 11
        elif rome[0] == 'V' and rome[1] == 'I':
            arab = 6
        elif rome == 'IV':
            arab = 4
        elif rome == 'IX':
            arab = 9
    if len(rome) == 3:
        if rome[0] == 'X' and rome[1] == 'X' and rome[2] == 'X':
            arab = 30
        elif rome[0] == 'X' and rome[1] == 'X' and rome[2] == 'V':
            arab = 25
        elif rome[0] == 'X' and rome[1] == 'X' and rome[2] == 'I':
            arab = 21
        elif rome[0] == 'X' and rome[1] == 'V' and rome[2] == 'I':
            arab = 16
        elif rome == 'XXV':
            arab = 25
        elif rome == 'XXI':
            arab = 21
    if len(rome) == 4:
        if rome == 'XXXI':
            arab = 31
        elif rome == 'XXXV':
            arab = 35
        elif rome == 'XXXV':
            arab = 35
        elif rome == 'XXVI':
            arab = 26
        elif rome == 'XXIV':
            arab = 24
        elif rome == 'XXIX':
            arab = 29
    if arab > 0:
        print("Арабское число:", arab)
    else:
        print("Не удалось распознать число")
elif chosen_task == "9":
    print("Введите данные медицинского обследования:")
    cholesterol = float(input("Уровень холестерина: "))
    sugar = float(input("Уровень сахара: "))
    weight = float(input("Вес (кг): "))
    height = float(input("Рост (м): "))
    pressure_up = int(input("Верхнее давление: "))
    pressure_down = int(input("Нижнее давление: "))
    age = int(input("Возраст: "))
    smoking = input("Курение (да/нет): ")
    imt = weight / (height * height)
    print("ИМТ =", imt)
    if imt < 16:
        print("Риск: критический (очень низкий вес)")
    elif imt > 40:
        print("Риск: критический (очень высокий вес)")
    else:
        otkloneniya = 0
        silnoe = 0
        if cholesterol >= 5.2:
            otkloneniya = otkloneniya + 1
            if cholesterol > 6.5:
                silnoe = 1
        if sugar >= 5.5:
            otkloneniya = otkloneniya + 1
            if sugar > 7.0:
                silnoe = 1
        if imt < 18.5 or imt > 24.9:
            otkloneniya = otkloneniya + 1
            if imt > 30:
                silnoe = 1
        if pressure_up < 110 or pressure_up > 140:
            otkloneniya = otkloneniya + 1
            if pressure_up > 140:
                silnoe = 1
        if smoking == "да":
            otkloneniya = otkloneniya + 1
        print("Отклонений:", otkloneniya)
        if otkloneniya >= 4 and smoking == "да":
            print("Риск: критический")
        elif otkloneniya >= 3 or silnoe >= 1:  # теперь silnoe всегда определена
            print("Риск: высокий")
        elif otkloneniya >= 1 or age > 45:
            print("Риск: умеренный")
        else:
            print("Риск: низкий")
else:
    print("Goodbye!")