print("Доступные способы быстрого вычисления:")
print("1. Умножение на 15")
print("2. Умножение двузначного числа на 11")
print("3. Возведение в квадрат числа, оканчивающегося на 5")
print("4. Умножение чисел с одинаковыми десятками (43 * 47)")
print("5. Возведение в квадрат трехзначного числа с 0 в середине")

a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))

if b == 15:
    print(f"Правило: {a} * 15 = (половина от {a} + {a}) и добавляем 0 или 5")
    if a % 2 == 0:
        polovina = a // 2
        summa = a + polovina
        resultat = summa * 10
        print(f"Шаг 1: {a} + {polovina} = {summa}")
        print(f"Шаг 2: так как число четное, добавляем 0 → {summa}0")
        print(f"ИТОГО: {a} * 15 = {resultat}")
    else:
        polovina = a // 2
        summa = a + polovina
        resultat = summa * 10 + 5
        print(f"Шаг 1: {a} + {polovina} = {summa} (половина нечетного числа с отбрасыванием остатка)")
        print(f"Шаг 2: так как число нечетное, добавляем 5 → {summa}5")
        print(f"ИТОГО: {a} * 15 = {resultat}")
elif b == 11 and 10 <= a <= 99:
    print(f"Правило: {a} * 11 = сумма цифр вставляется между цифр числа")
    desyatki = a // 10
    edinicy = a % 10
    summa = desyatki + edinicy
    print(f"Шаг 1: Складываем цифры: {desyatki} + {edinicy} = {summa}")
    if summa < 10:
        resultat = desyatki * 100 + summa * 10 + edinicy
        print(f"Шаг 2: Вставляем сумму между цифр: {desyatki}{summa}{edinicy}")
        print(f"ИТОГО: {a} * 11 = {resultat}")
    else:
        resultat = (desyatki + 1) * 100 + (summa - 10) * 10 + edinicy
        print(f"Шаг 2: Сумма больше 9, переносим 1 в разряд сотен: {desyatki + 1}{summa - 10}{edinicy}")
        print(f"ИТОГО: {a} * 11 = {resultat}")
elif a == b and a % 10 == 5 and a < 100:
    print(f"Правило: {a}² = (цифра десятков × (цифра десятков + 1)) и приписываем 25")
    desyatki = a // 10
    proizvedenie = desyatki * (desyatki + 1)
    print(f"Шаг 1: {desyatki} × {desyatki + 1} = {proizvedenie}")
    print(f"Шаг 2: Приписываем 25 → {proizvedenie}25")
    resultat = proizvedenie * 100 + 25
    print(f"ИТОГО: {a} × {a} = {resultat}")
elif a // 10 == b // 10 and (a % 10) + (b % 10) == 10 and a != b:
    print(f"Правило: {a} × {b} = (десятки × (десятки + 1)) и приписываем произведение единиц")
    desyatki = a // 10
    ed_a = a % 10
    ed_b = b % 10
    proizv_des = desyatki * (desyatki + 1)
    proizv_ed = ed_a * ed_b
    print(f"Шаг 1: {desyatki} × {desyatki + 1} = {proizv_des}")
    print(f"Шаг 2: {ed_a} × {ed_b} = {proizv_ed}")
    if proizv_ed < 10:
        print(f"Шаг 3: Приписываем 0 перед произведением единиц (так как оно однозначное)")
        resultat = proizv_des * 100 + proizv_ed
        print(f"ИТОГО: {proizv_des}{proizv_ed:02d} = {resultat}")
    else:
        resultat = proizv_des * 100 + proizv_ed
        print(f"ИТОГО: {proizv_des}{proizv_ed} = {resultat}")
elif a == b and 100 <= a <= 999 and (a // 10) % 10 == 0:
    print(f"Правило: {a}² = (первая цифра)² | 2×(первая×последняя) | (последняя)²")
    sotni = a // 100
    edinicy = a % 10
    ch1 = sotni * sotni
    ch2 = 2 * sotni * edinicy
    ch3 = edinicy * edinicy
    print(f"Шаг 1: {sotni}² = {ch1}")
    print(f"Шаг 2: 2 × {sotni} × {edinicy} = {ch2}")
    print(f"Шаг 3: {edinicy}² = {ch3:02d}")
    if ch2 >= 100:
        perenos = ch2 // 100
        ch1 = ch1 + perenos
        ch2 = ch2 % 100
        print(f"Шаг 4: Средняя часть {ch2 + perenos * 100} больше 99, переносим {perenos} в первую часть")
        print(f"Первая часть становится: {ch1}")
        print(f"Средняя часть становится: {ch2:02d}")
    resultat = ch1 * 10000 + ch2 * 100 + ch3
    print(f"ИТОГО: {a} × {a} = {resultat}")
else:
    print("Для этих чисел нет специального способа умножения.")
    print("Считаем обычным способом:")
    print(f"{a} × {b} = {a * b}")
    if b >= 10 and b <= 99:
        ed = b % 10
        des = b // 10
        print(f"\nИли подробно (умножение в столбик):")
        print(f"{a} × {ed} = {a * ed}")
        if des > 0:
            print(f"{a} × {des} = {a * des} (сдвигаем на десяток)")
            print(f"Складываем: {a * ed} + {a * des * 10} = {a * b}")