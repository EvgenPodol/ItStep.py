# Завдання 1
# Напишіть функцію, яка отримує ім’я студента та
# виводить повідомлення:
# «You are welcome, [студент]»
# За замовчуванням, має бути ваше ім’я

# def greet_student(name: str = "Ваше ім'я") -> None:
#     print(f"You are welcome, {name}")
#
# entered_name = input("Введіть ваше ім'я: ").strip()
# if entered_name:
#     greet_student(entered_name)
# else:
#     greet_student()

# Завдання 2
# Напишіть функцію, яка отримує два числа як
# параметри та тип операції, що з ними можна зробити:
# ● Якщо він add, то поверніть суму чисел
# ● Якщо diff, то поверніть різницю чисел
# ● Якщо mult, то поверніть добуток чисел
# ● Якщо щось інше, виведіть інформацію про помилку
# За замовчуванням add

# def calculate(a: float, b: float, operation: str = "add") -> float | None:
#     if operation == "add":
#         return a + b
#     if operation == "diff":
#         return a - b
#     if operation == "mult":
#         return a * b
#
#     print(f"Помилка: невідома операція '{operation}'. Доступні: add, diff, mult.")
#     return None
#
# # Приклади використання
#
# print(calculate(5, 3))
# print(calculate(5, 3, "diff"))
# print(calculate(5, 3, "mult"))
# calculate(5, 3, "div")

# Завдання 3
# Напишіть функцію, яка отримує назву свята та список
# гостей(за замовчуванням порожній).
# Виведіть кожному гостю повідомлення:
# «[ім’я], you are invited to [назва свята]»
# Якщо гостей немає, то потрібно вивести No guests


def invite_guests(event_name: str, guests: list[str] | None = None) -> None:
    if not guests:
        print("No guests")
        return

    for guest in guests:
        print(f"{guest}, you are invited to {event_name}")


# Приклади використання

invite_guests("Новий рік", ["Анна", "Марк", "Олена"])
invite_guests("День народження")
