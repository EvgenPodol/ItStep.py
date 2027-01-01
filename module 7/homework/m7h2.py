# Завдання 1
# Напишіть програму менеджера витрат
# Функціонал:
# 1. показати всі витрати(лише числа)
# 2. додати нову витрату
# 3. показати найбільшу витрату
# 4. показати відсоток витрат більших за певне
# число
# 5. вихід
# Для кожного пункту(окрім виходу) напишіть
# відповідну функцію.
# Також додатково напишіть допоміжні функції
# ● показати опції
# ● отримати додатне число від користувач


def show_options():
    print("\n--- Менеджер витрат ---")
    print("1. Показати всі витрати")
    print("2. Додати нову витрату")
    print("3. Показати найбільшу витрату")
    print("4. Показати відсоток витрат більших за певне число")
    print("5. Вихід")


def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            else:
                print("Помилка: число має бути більшим за 0. Спробуйте ще раз.")
        except ValueError:
            print("Помилка: будь ласка, введіть коректне число.")


def show_expenses(expenses):
    if not expenses:
        print("Список витрат порожній.")
        return
    print("Ваші витрати:", *expenses)


def add_expense(expenses):
    amount = get_positive_number("Введіть суму нової витрати: ")
    expenses.append(amount)
    print(f"Витрату {amount} успішно додано.")


def show_max_expense(expenses):
    if not expenses:
        print("Список витрат порожній, немає чого порівнювати.")
        return
    print(f"Найбільша витрата: {max(expenses)}")


def show_percentage_above(expenses):
    if not expenses:
        print("Список витрат порожній.")
        return

    threshold = get_positive_number("Введіть порогове число: ")
    count_above = sum(1 for exp in expenses if exp > threshold)
    percentage = (count_above / len(expenses)) * 100
    print(f"Відсоток витрат, більших за {threshold}: {percentage:.2f}%")


def main():
    expenses = []

    while True:
        show_options()
        choice = input("Оберіть опцію (1-5): ").strip()

        if choice == "1":
            show_expenses(expenses)
        elif choice == "2":
            add_expense(expenses)
        elif choice == "3":
            show_max_expense(expenses)
        elif choice == "4":
            show_percentage_above(expenses)
        elif choice == "5":
            print("Роботу завершено. До побачення!")
            break
        else:
            print("Невірний вибір. Будь ласка, введіть число від 1 до 5.")


if __name__ == "__main__":
    main()
