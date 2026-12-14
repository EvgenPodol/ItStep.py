# Завдання 1
# Створіть список кольорів [“black”, “yellow”, “blue”]
# ● Виведіть усі кольори(через цикл)
# ● Виведіть кольори які починаються на b
# ● Виведіть кольори де більше 5-ти літер
# ● Добавте кольори red, green, purple
# ● Зробіть усі слова в списку upper
# ● Видаліть blue
# ● Відсортуйте список в алфавітному порядку
# ● У списку що вийшов виведіть елементи у форматі:
# ○ 1. колір
# ○ 2. колір

# colors = ["black", "yellow","blue"]
#
# #Виведіть усі кольори(через цикл)
# print("Виведіть усі кольори(через цикл)")
#
# for color in colors:
#     print(color)
# print()
#
# #Виведіть кольори які починаються на b
# print("Виведіть кольори які починаються на b")
#
# for color in colors:
#     if color[0] == "b":
#         print(color)
# print()
#
# #Виведіть кольори де більше 5-ти літер
# print("Виведіть кольори де більше 5-ти літер")
#
# for color in colors:
#     if len(color) >= 5:
#         print(color)
# print()
#
# #Добавте кольори red, green, purple
#
# colors.append("red")
# colors.append("green")
# colors.append("purple")
#
# #Зробіть усі слова в списку upper
# print("Зробіть усі слова в списку upper")
#
# for i in range(len(colors)):
#     colors[i] = colors[i].upper()
#     print(colors[i])
# print()
#
# #Видаліть blue
# colors.remove("BLUE")
#
# #Відсортуйте список в алфавітному порядку
# print("Відсортуйте список в алфавітному порядку")
#
# colors.sort()
# print(colors)
# print()
#
# #У списку що вийшов виведіть елементи у форматі:
# print("У списку що вийшов виведіть елементи у форматі:")
#
# for i in range(len(colors)):
#     print(f"{i+1}. {colors[i]}")

# Завдання 2
# Користувач вводить слова через пропуск. Потрібно до
# кожного слова добавити ** на початку та в кінці і вивести
# результат через кому.
# Приклад: **яблуко**, **груша**, **персик**

# words = input("Введіть слова через пропуск: ").split()
#
# for i in range(len(words)):
#     words[i] = f"**{words[i]}**"
# result = ", ".join(words)
# print(result)

# Завдання 3
# Є два списки:
# ● товари – ["хліб", "молоко", "сир", "яблука", "кава"]
# ● ціни – [20.5, 28.0, 120.0, 45.3, 89.9]
# Користувач вводить назву товару, якщо такого товару
# немає, повідомити про це.
# Якщо товари є, то отримати його індекс та вивести
# відповідну ціну.
# Виправіть помилку в коді

# products = ["хліб", "молоко", "сир", "яблука", "кава"]
# prices = [20.5, 28.0, 120.0, 45.3, 89.9]
#
# product = input("Введіть назву товару: ")
#
# if product in products:
#     price = prices[products.index(product)]
#     print(f"Ціна товару {product}: {price} грн")
# else:
#     print("Такого товару немає в списку.")

# Завдання 4
# На основі попереднього завдання створіть консольну
# програму магазину. Функціонал:
# ● додати товар до кошика
# ● видалити товар з кошика
# ● вивести загальну ціну
# ● очистити кошик
# ● добавити новий товар у магазин
# ● вихід
# Для цього створіть список counts де зберігатимуться
# кількості відповідних товарів у кошику
products = ["хліб", "молоко", "сир", "яблука", "кава"]
prices = [20.5, 28.0, 120.0, 45.3, 89.9]
counts = [0] * len(products)

while True:
    print("\n1. Додати товар до кошика")
    print("2. Видалити товар з кошика")
    print("3. Вивести загальну ціну")
    print("4. Очистити кошик")
    print("5. Добавити новий товар у магазин")
    print("6. Вихід")

    menu = input("Оберіть дію: ")

    if menu == "1":
        product = input("Введіть назву товару: ")
        if product in products:
            count = int(input("Введіть кількість: "))
            idx = products.index(product)
            counts[idx] += count
        else:
            print("Такого товару немає в списку.")

    elif menu == "2":
        product = input("Введіть назву товару: ")
        if product in products:
            count = int(input("Скільки видалити: "))
            idx = products.index(product)
            counts[idx] -= count
            if counts[idx] < 0:
                counts[idx] = 0
        else:
            print("Такого товару немає в списку.")

    elif menu == "3":
        total = 0
        for i in range(len(products)):
            total += prices[i] * counts[i]
        print(f"Загальна ціна: {total} грн")

    elif menu == "4":
        counts = [0] * len(products)
        print("Кошик очищено.")

    elif menu == "5":
        new_product = input("Введіть назву нового товару: ")
        new_price = float(input("Введіть ціну нового товару: "))
        products.append(new_product)
        prices.append(new_price)
        counts.append(0)

    elif menu == "6":
        break
