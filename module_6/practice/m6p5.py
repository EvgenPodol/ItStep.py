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

# print(
#     "1. додати нового студента \n2. переглянути всіх студентів \n3. знайти студента за прізвищем \n"
#     "4. додати оцінку студенту \n5. показати середній бал студента \n6. видалити студента \n7. Вихід"
# )
#
# system = []
#
# while True:
#     choice = input("Введіть пункт меню: ")
#
#     if choice == "1":
#         surname = input("Введіть прізвище студента: ")
#         name = input("Введіть ім'я студента: ")
#         age = input("Введіть вік студента:")
#         specialty = input("Введіть спеціальність студента: ")
#
#         student = {
#             "surname": surname,
#             "name": name,
#             "age": age,
#             "specialty": specialty,
#             "grades": [],
#         }
#         system.append(student)
#         print("Студента додано!")
#
#     elif choice == "2":
#         if not system:
#             print("Список порожній")
#         else:
#             for student in system:
#                 print(
#                     f"{student['surname']} {student['name']}, "
#                     f"вік: {student['age']}, "
#                     f"спеціальність: {student['specialty']}, "
#                     f"оцінки: {student['grades']}"
#                 )
#
#     elif choice == "3":
#         search_surname = input("Введіть прізвище для пошуку: ").strip().lower()
#         found = False
#
#         for student in system:
#             if student["surname"].strip().lower() == search_surname:
#                 print(
#                     f"{student['surname']} {student['name']}, "
#                     f"вік: {student['age']}, "
#                     f"спеціальність: {student['specialty']}, "
#                     f"оцінки: {student['grades']}"
#                 )
#                 found = True
#         if not found:
#             print("Такого студента немає.")
#
#     elif choice == "4":
#         target_surname = input("Введіть призвище для пошуку: ").strip().lower()
#         found = False
#
#         for student in system:
#             if student["surname"].strip().lower() == target_surname:
#                 grade = int(
#                     input(
#                         f"Введіть оцінку для {student['surname']} {student['name']}: "
#                     )
#                 )
#                 student["grades"].append(grade)
#                 found = True
#
#         if not found:
#             print("немає такого студенту.")
#
#     elif choice == "5":
#         target_surname = input("Введіть прізвище студента: ").strip().lower()
#         found = False
#
#         for student in system:
#             if student["surname"].strip().lower() == target_surname:
#                 grades = student["grades"]
#                 if not grades:
#                     print(
#                         f"У студента {student['surname']} {student['name']} ще немає оцінок."
#                     )
#                 else:
#                     avg_grade = round(sum(grades) / len(grades), 2)
#                     print(
#                         f"Середній бал {student['surname']} {student['name']}: {avg_grade}"
#                     )
#                 found = True
#
#         if not found:
#             print("Немає такого студента.")
#
#     elif choice == "6":
#         target_surname = input("Введіть прізвище студента: ").strip().lower()
#         found = False
#
#         for i in range(len(system) -1, -1, -1):
#             if system[i]["surname"].strip().lower() == target_surname:
#                 removed = system.pop(i)
#                 print(f"Студента {removed['surname']} {removed['name']} видалено.")
#                 found = True
#         if not found:
#             print("Такого студента немає: ")
#     elif choice == "7":
#         print("Дякую! До побачення")
#         break

# Завдання 4
# Реалізуйте алгоритм бінарного пошуку.
# У вас є великий список слів відсортованих за
# алфавітом та слово яке треба в ньому знайти.
# Спочатку подивіться в середину списку.
# ● якщо ваше слово знаходиться раніше в списку, то
# далі дивіться в першу половину списку
# ● якщо пізніше – дивіться в другу половину
# Продовжуйте поки або не знайдете слово, або не
# закінчиться сам список
# Список слів
# Слова можна перевіряти яке знаходиться раніше по
# алфавіту, ось так
# if word1 < word2:

# words = [
#     "абрикос",
#     "банан",
#     "виноград",
#     "груша",
#     "кавун",
#     "лимон",
#     "мандарин",
#     "персик",
#     "слива",
#     "яблуко",
# ]
#
# target_word = input("Введіть слово для пошуку: ").strip().lower()
#
# left = 0
# right = len(words) - 1
# found_index = -1
#
# while left <= right:
#     mid = (left + right) // 2
#     mid_word = words[mid]
#
#     if mid_word == target_word:
#         found_index = mid
#         break
#     elif target_word < mid_word:
#         right = mid - 1
#     else:
#         left = mid + 1
#
# if found_index != -1:
#     print(f"Слово '{target_word}' знайдено на позиції {found_index}.")
# else:
#     print(f"Слово '{target_word}' відсутнє у списку.")
#

# Завдання 5
# Є список з логами веб-сервісу у форматі
# [ІР-адреса] – [дата/час] – “[метод] [URL] [HTTPверсія]” – [статус]
# ● розбийте усі логи на складові чаастини
# ● виведіть унікальні URL адреси на які робились
# запити
# ● скільки було зроблено запитів з методом POST GET
# та DELETE
# ● виведіть ті логи які закінчились помилкою(статус не
# 200 OK)
# Посилання на логи

# logs = [
#     '192.168.1.1 – 2025-06-01T12:00:00 – "GET /home HTTP/1.1" – 200 OK',
#     '192.168.1.2 – 2025-06-01T12:01:00 – "POST /login HTTP/1.1" – 403 Forbidden',
#     '192.168.1.3 – 2025-06-01T12:02:00 – "DELETE /user/123 HTTP/1.1" – 200 OK',
#     '192.168.1.4 – 2025-06-01T12:03:00 – "GET /about HTTP/1.1" – 404 Not Found',
#     '192.168.1.1 – 2025-06-01T12:04:00 – "GET /home HTTP/1.1" – 200 OK',
#     '192.168.1.5 – 2025-06-01T12:05:00 – "POST /upload HTTP/1.1" – 500 Internal Server Error',
# ]
#
# parsed_logs = []
# unique_urls = set()
# method_counts = {"POST": 0, "GET": 0, "DELETE": 0}
# error_logs = []
#
# for entry in logs:
#     parts = [part.strip() for part in entry.split(" – ")]
#     ip, timestamp, request_part, status = parts
#
#     clean_request = request_part.strip('"')
#     method, url, http_version = clean_request.split()
#
#     parsed_logs.append(
#         {
#             "ip": ip,
#             "timestamp": timestamp,
#             "method": method,
#             "url": url,
#             "http_version": http_version,
#             "status": status,
#         }
#     )
#
#     unique_urls.add(url)
#
#     if method in method_counts:
#         method_counts[method] += 1
#
#     if status != "200 OK":
#         error_logs.append(entry)
#
# print("1. Розібрані логи:")
# for item in parsed_logs:
#     print(f"  {item}")
#
# print("\n2. Унікальні URL:")
# for url in sorted(unique_urls):
#     print(f"  {url}")
#
# print("\n3. Кількість запитів за методами:")
# for method, count in method_counts.items():
#     print(f"  {method}: {count}")
#
# print("\n4. Логи з помилками (статус не 200 OK):")
# for err in error_logs:
#     print(f"  {err}")

# Завдання 6
# Користувач вводить слова через пропуск. Виведіть
# таку статистику:
# ● кількість слів
# ● середня довжина слова
# ● найдовше слово
# ● найкоротше слово
# Додатково: якщо найдовших(найкоротших) слів
# декілька то вивести усі

# text = input("Введіть слова через пробіл: ").strip()
# words_list = text.split()
#
# if not words_list:
#     print("Ви не ввели жодного слова.")
# else:
#     total_words = len(words_list)
#     avg_length = round(sum(len(w) for w in words_list) / total_words, 2)
#
#     max_len = max(len(w) for w in words_list)
#     min_len = min(len(w) for w in words_list)
#
#     longest_words = [w for w in words_list if len(w) == max_len]
#     shortest_words = [w for w in words_list if len(w) == min_len]
#
#     print(f"Кількість слів: {total_words}")
#     print(f"Середня довжина слова: {avg_length}")
#     print(f"Найдовші слова ({max_len} симв.): {', '.join(longest_words)}")
#     print(f"Найкоротші слова ({min_len} симв.): {', '.join(shortest_words)}")
