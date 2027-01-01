# Завдання 1
# Напишіть функцію яка виводить на екран цитати(на
# трьох рядках з лапками)
# “Don't let the noise of others' opinions
# drown out your own inner voice.”
# Steve Job
# Використовуючи цю функцію виведіть цитати 3 рази

# def print_quote():
#     print(
#         '“Don\'t let the noise of others\' opinions\n'
#         "drown out your own inner voice.”\n"
#         "Steve Job"
#     )
#
# for t in range(3):
#     print_quote()
#     print()

# авдання 2
# Напишіть функцію, яка розраховує вартість доставки
# Параметри: вартість замовлення
# Логіка:
# ● якщо вартість замовлення більше 1000 грн –
# доставка безкоштовна
# ● якщо менше – доставка 80 грн
# Результат: число, вартість доставки
# Розставте рядки коду у правильному порядку

# def calculate_delivery(order_price):
#     if order_price > 1000:
#         result = 0
#     else:
#         result = 80
#     return result
#
#
# delivery = calculate_delivery(1500)
# print(delivery)

# Завдання 3
# Напишіть функцію, яка просить користувача ввести
# додатнє число(вік, вартість тощо). Якщо користувач
# вводить від’ємне число, то продовжувати запитувати
# Параметри: текст підказки(можете використати його у
# функції input)
# Результат: число, додатнє число, яке ввів користувач
# Є код, який використовує цю функцію, використайте
# його для перевірки

# def get_positive_number(prompt):
#     while True:
#         value = float(input(prompt))
#         if value >= 0:
#             return value
#         print("Число не може бути від'ємним. Спробуйте ще раз.")
#
#
# # Перевірка роботи функції
# age = get_positive_number("Введіть ваш вік: ")
# print("Ваш вік:", age)

# Завдання 4
# Використовуючи функції з завдання 2 та завдання 3,
# напишіть таку програму
# Користувач вводить вартість замовлення(якщо число
# від’ємне, то запитати ще раз)
# Виведіть ціну доставки та загальну ціну до сплати

# def calculate_delivery(order_amount):
#     if order_amount > 1000:
#         return 0
#     return 80
#
#
# def get_positive_number(prompt):
#     while True:
#         value = float(input(prompt))
#         if value >= 0:
#             return value
#         print("Вартість не може бути від'ємною. Спробуйте ще раз.")
#
#
# order_amount = get_positive_number("Введіть вартість замовлення (грн): ")
# delivery_cost = calculate_delivery(order_amount)
# total_cost = order_amount + delivery_cost
#
# print(f"Вартість доставки: {delivery_cost} грн")
# print(f"Загальна сума до сплати: {total_cost} грн")

# Завдання 5
# Напишіть функцію, яка відображає горизонтальну або
# вертикальну лінію.
# Параметри:
# ● int - довжина лінії
# ● str - символ для заповнення
# ● bool - логічна змінна(назвіть її is_horizontal) чи
# робити лінію горизонтальною
# Приклад роботи:
# ● ім’я_функції(7, “*”, True) – горизонтальна лінія з
# семи зірочок
# ● ім’я_функції(5, “|”, False) – вертикальна лінія з 5
# паличок

# def draw_line(length, symbol, is_horizontal):
#     if is_horizontal:
#         print(symbol * length)
#     else:
#         for _ in range(length):
#             print(symbol)
#
#
# draw_line(7, "*", True)
# print()
# draw_line(5, "|", False)

# Завдання 6
# У кінотеатрі діє акція, при купівлі від 4 квитків
# знижка 10%
# У кінотеатрі також є 2 види квитків:
# ● звичайний – 150 грн
# ● VIP – 250 грн
# Напишіть функцію яка повертає вартість замовлення
# Параметри:
# ● int – кількість квитків
# ● str – тип квитків(звичайний або VIP)
# Результат: float, вартість покупки
# З допомогою цієї функції(та можливо функцій з
# попередніх завдань) напишіть програму
# Програма має такі опції
# 1. показати ціни на квитки
# 2. купити квитки
# 3. вихід
# Користувач обирає варіант з меню поки не натисне
# вихід
# За потреби можете написати додаткові функції

# def calculate_tickets_price(count, ticket_type):
#     ticket_type = ticket_type.strip().lower()
#
#     if ticket_type == "звичайний":
#         price_per_ticket = 150
#     elif ticket_type == "vip":
#         price_per_ticket = 250
#     else:
#         return 0.0
#
#     total = float(count * price_per_ticket)
#
#     if count >= 4:
#         total *= 0.9
#
#     return total
#
#
# def show_prices():
#     print("\n--- Ціни на квитки ---")
#     print("Звичайний квиток: 150 грн")
#     print("VIP квиток: 250 грн")
#     print("Знижка 10% при купівлі від 4 квитків!")
#
#
# while True:
#     print("\nМеню:")
#     print("1. Показати ціни на квитки")
#     print("2. Купити квитки")
#     print("3. Вихід")
#
#     choice = input("Оберіть пункт (1-3): ").strip()
#
#     if choice == "1":
#         show_prices()
#     elif choice == "2":
#         ticket_type = input("Введіть тип квитка (звичайний / VIP): ")
#         count = int(input("Введіть кількість квитків: "))
#
#         if count <= 0:
#             print("Кількість квитків має бути більшою за 0.")
#             continue
#
#         total_price = calculate_tickets_price(count, ticket_type)
#         if total_price == 0.0:
#             print("Невідомий тип квитка.")
#         else:
#             print(f"Вартість замовлення: {total_price:.2f} грн")
#     elif choice == "3":
#         print("До побачення!")
#         break
#     else:
#         print("Невірний вибір. Спробуйте ще раз.")

# Завдання 7
# Напишіть функцію яка перевіряє чи пароль надійний.
# Надійний пароль повинен:
# ● Бути довшим за 8 символів
# ● Містити хоча б одну цифру
# ● Містити хоча б одну літеру
# Параметри: str – пароль
# Результат: bool – True якщо пароль надійний, інакше
# False
# З допомогою цієї функції напишіть програму
# Користувач вводить свої варіанти паролю поки не
# введе надійний.
# За потреби можете зробити додаткові функції

# def is_strong_password(password):
#     if len(password) <= 8:
#         return False
#
#     has_digit = False
#     has_letter = False
#
#     for char in password:
#         if char.isdigit():
#             has_digit = True
#         if char.isalpha():
#             has_letter = True
#
#     return has_digit and has_letter
#
#
# while True:
#     user_password = input("Введіть пароль: ")
#     if is_strong_password(user_password):
#         print("Пароль надійний! Доступ дозволено.")
#         break
#     print(
#         "Пароль ненадійний. Він має бути довшим за 8 символів "
#         "та містити хоча б одну цифру і одну літеру."
#     )
