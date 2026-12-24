# Завдання 1
# Напишіть функцію яка виводить на екран елементи
# списку, кожен на окремому рядку та з невеликим
# відступом(4 пробіли). Перед елементами списку треба ще
# вивести певну фразу
# Якщо список порожній, то просто вивести фразу:
# Список порожній
# Параметри:
# ● list – сам список
# ● str – фраза на початку

# def print_list(items: list, prefix: str) -> None:
#     if not items:
#         print("Список порожній")
#         return
#
#     print(prefix)
#     for item in items:
#         print(f"    {item}")
#
# print_list(["яблоко", "банан", "груша"], "Фрукты:")

# Завдання 2
# Напишіть функцію, яка повертає список тих імен, які
# починаються на певну літеру
# Параметри:
# ● list – список всіх імен
# ● str – літера, може бути малою
# Результат: list – список імен, які починаються на
# потрібну літеру

# def find_names(names: list[str], letter: str) -> list[str]:
#     if not names or not letter:
#         return []
#
#     target = letter[0].lower()
#     correct_names = []
#
#     for name in names:
#         if name and name[0].lower() == target:
#             correct_names.append(name)
#
#     return correct_names
#
#
# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names(names, "а")
#
# print(filtered_names)
# # ['Анна', 'Андрій', 'Артем']

# Завдання 3
# Напишіть функцію яка видаляє певний елемент зі
# списку.
# Параметри:
# ● list – список елементів
# ● str – елемент для видалення
# Функція нічого не повертає, список повинен
# змінитися за межами функції


def remove_item(items: list[str], target: str) -> None:
    while target in items:
        items.remove(target)


fruits = ["яблуко", "банан", "груша", "банан"]
remove_item(fruits, "банан")
print(fruits)
