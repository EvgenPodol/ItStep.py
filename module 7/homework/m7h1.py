# Завдання 1
# Напишіть функцію, яка відображає наступний текст
# “Don't compare yourself with anyone in this world…
# if you do so, you are insulting yourself.”
# Bill Gates

# def bill_gates():
#     print("\"Don't compare yourself with anyone in this world…\n"
#           "if you do so, you are insulting yourself\"\n")
#
#     text = "Bill Gates"
#     width = 80
#
#     print(text.rjust(width))
#
#
# bill_gates()

# Завдання 2
# Напишіть функцію, яка відображає пустий(лише межі)
# або заповнений квадрат.
# Параметри:
# ● int – довжина сторони
# ● str – символ для заповнення
# ● bool - логічна змінна(назвіть її is_full) чи квадрат має
# бути заповненим

# def cube(n, symbol, is_full):
#     if n <= 0:
#         return
#
#     if n == 1:
#         print(symbol)
#         return
#
#     # Верхня лінія
#     print(symbol * n)
#
#     # Середні рядки
#     for i in range(n - 2):
#         if is_full:
#             middle = symbol * (n - 2)
#         else:
#             middle = " " * (n - 2)
#         print(symbol + middle + symbol)
#
#     # Нижня лінія
#     print(symbol * n)
#
#
# # Запитуємо дані у людини:
# n = int(input("Введіть розмір квадрата: "))
# symbol = input("Введіть символ: ")
# full_answer = input("Заповнити всередині? (так/ні): ")
#
# # Перетворюємо відповідь у True або False:
# is_full = full_answer.lower() in ("так", "yes", "y", "true", "1")
#
# # Викликаємо функцію з даними людини:
# cube(n, symbol, is_full)

# Завдання 3
# У кав’ярні подають такі напої
# ● Еспресо – 60 грн
# ● Американо – 75 грн
# ● Капучино – 90 грн
# ● Латте – 100 грн
# Напишіть функцію, яка повертає вартість замовлення
# Параметри:
# ● int – кількість чашок кави
# ● str – назва кави
# Результат: int, вартість замовлення
# Напишіть також функцію яка показує меню кав’ярні
# Використовуючи ці функції напишіть програму з таким
# функціоналом
# 1. показати меню
# 2. замовити каву
# 3. вихід

COFFEES = {
    "Еспресо": 60,
    "Американо": 75,
    "Капучино": 90,
    "Латте": 100,
}

# Всі мої def:


def calculate_order(cups, coffe_name):
    return COFFEES[coffe_name] * cups


def menu_program():
    menus = ["1. показати меню", "2. замовити каву", "3. вихід"]
    width = 36
    print("=" * width)
    print(f"{'МЕНЮ ПРОГРАМИ':^{width}}")
    print("=" * width)

    for item in menus:
        print(f"{item:<26}")
    print("=" * width)


def menu_coffe():
    width = 36
    print("=" * width)
    print(f"{'МЕНЮ КОФЕЙНИ':^{width}}")  #:^ - виравнює по центру
    print("=" * width)

    for dish, price in COFFEES.items():
        print(f"{dish:.<26}{price:.>6} грн")
    print("=" * width)


# Починається код


while True:
    menu_program()
    choice = input("Введіть варіант:")

    if choice == "1":
        menu_coffe()
    elif choice == "2":
        menu_coffe()
        coffe_name = input("введіть яке бажаєте кофе: ")
        if coffe_name in COFFEES:
            cups = int(input("Введіть кількість чашок: "))
            total = calculate_order(cups, coffe_name)
            print(f"Вартість замовлення: {total} грн")
        else:
            print("Бро! такого немає!")
            continue

        print()

    elif choice == "3":
        print("До побачення!")
        break

    else:
        print("введено бог зна шо!")
