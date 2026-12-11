# Завдання 1
# Є список з іменами. Видаліть лишні пробіли і
# переведіть їх у формат “Прізвище Ім’я”
# Дивись сюди

# names = [" іванов пЕТРО","сидорЕНКО марія "," Коваленко    АНДРІЙ"," мИХАЙЛЕНКО оЛЕНА   ",]
#
# correct_name = []
#
# for item in names:
#     parts = item.strip().split()
#     if len(parts) >= 2:
#         surname = parts[0].capitalize()
#         name = parts[1].capitalize()
#         correct_name.append(f"{surname} {name}")
#
# print(correct_name)

# Завдання 2
# Є список який потенційно містить номери
# банківських карток. Для кожного елемента списку:
# ● видаліть усі пробіли та дефіси
# ● якщо рядок складається не з цифр або містить не 16
# символів – видаліть
# ● створіть новий список куди добавте замасковані
# номери(лишаєте лише перші та останні 4 цифри а
# решту замінити на *, приклад 1234********7896
# Дивись сюди


# bad_passwords = [
#     "1234 5678 9012 3456",  # ОК
#     " 4444-3333-2222-1111",  # OK
#     "abcd efgh ijkl mnop",  # wrong
#     "000011112222333",  # wrong(15 цифр)
#     "9999-8888-7777-6666",  # OK
#     "1111 2222 3333 4444 extra",  # wrong(є літери)
#     "5555-6666-7777-8888",  # OK
# ]
#
# masked_cards = []
#
# for card in bad_passwords:
#     cleaned = card.replace(" ", "").replace("-", "")
#     if len(cleaned) == 16 and cleaned.isdigit():
#         masked = f"{cleaned[:4]}-{'*' * 8}{cleaned[-4:]}"
#         masked_cards.append(masked)
# print("\n".join(masked_cards))


# Завдання 3
# Створіть систему з роботою даними студентів. Кожен
# студент має: ім’я, прізвище, вік, спеціальність, та список
# оцінок
# Додайте такий функціонал:
# 1. додати нового студента
# 2. переглянути всіх студентів
# 3. знайти студента за прізвищем
# 4. додати оцінку студенту
# 5. показати середній бал студента
# 6. видалити студента
# 7. вихід

print(
    "1. додати нового студента \n2. переглянути всіх студентів \n3. знайти студента за прізвищем \n"
    "4. додати оцінку студенту \n5. показати середній бал студента \n6. видалити студента \n7. Вихід"
)

system = []

while True:
    choice = input("Введіть пункт меню: ")

    if choice == "1":
        surname = input("Введіть прізвище студента: ")
        name = input("Введіть ім'я студента: ")
        age = input("Введіть вік студента:")
        specialty = input("Введіть спеціальність студента: ")

        student = {
            "surname": surname,
            "name": name,
            "age": age,
            "specialty": specialty,
            "grades": [],
        }
        system.append(student)
        print("Студента додано!")

    elif choice == "2":
        if not system:
            print("Список порожній")
        else:
            for student in system:
                print(
                    f"{student['surname']} {student['name']}, "
                    f"вік: {student['age']}, "
                    f"спеціальність: {student['specialty']}, "
                    f"оцінки: {student['grades']}"
                )

    elif choice == "3":
        search_surname = input("Введіть прізвище для пошуку: ").strip().lower()
        found = False

        for student in system:
            if student["surname"].strip().lower() == search_surname:
                print(
                    f"{student['surname']} {student['name']}, "
                    f"вік: {student['age']}, "
                    f"спеціальність: {student['specialty']}, "
                    f"оцінки: {student['grades']}"
                )
                found = True
        if not found:
            print("Такого студента немає.")

    elif choice == "4":
        target_surname = input("Введіть призвище для пошуку: ").strip().lower()
        found = False

        for student in system:
            if student["surname"].strip().lower() == target_surname:
                grade = int(
                    input(
                        f"Введіть оцінку для {student['surname']} {student['name']}: "
                    )
                )
                student["grades"].append(grade)
                found = True

        if not found:
            print("немає такого студенту.")

    elif choice == "5":
        target_surname = input("Введіть прізвище студента: ").strip().lower()
        found = False

        for student in system:
            if student["surname"].strip().lower() == target_surname:
                grades = student["grades"]
                if not grades:
                    print(
                        f"У студента {student['surname']} {student['name']} ще немає оцінок."
                    )
                else:
                    avg_grade = round(sum(grades) / len(grades), 2)
                    print(
                        f"Середній бал {student['surname']} {student['name']}: {avg_grade}"
                    )
                found = True

        if not found:
            print("Немає такого студента.")

    elif choice == "7":
        print("Дякую! До побачення")
        break
