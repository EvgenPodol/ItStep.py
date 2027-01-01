# Завдання 1
# Напишіть власний модуль string_utils.py з наступними
# функціями:
# ● Видалення знаків пунктуації з рядка: ,.?!;:
# ● Підрахунок кількості голосних у рядку
# ● Перевірка чи є рядок паліндромом(читається
# однаково задом наперед)
# Додатково у файлі string_utils.py напишіть код
# перевірки роботи функцій: користувач вводить назву
# функції та рядок, потрібно вивести результат.
# Ця перевірка не повинна запускатись при імпорті в
# іншому файл


def remove_punctuation(text):
    for ch in ",.?!;:":
        text = text.replace(ch, "")
    return text


def count_vowels(text):
    vowels = "aeiouyаеєиіїоуюяAEIOUYАЕЄИІЇОУЮЯ"
    count = 0
    for ch in text:
        if ch in vowels:
            count += 1
    return count


def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


# Этот блок запускается ТОЛЬКО если открыть сам string_utils.py.
# Если подключить его из другого файла — этот код НЕ выполнится.
if __name__ == "__main__":
    name = input("Какую функцию запустить? ")
    text = input("Введи строку: ")

    if name == "remove_punctuation":
        print(remove_punctuation(text))
    elif name == "count_vowels":
        print(count_vowels(text))
    elif name == "is_palindrome":
        print(is_palindrome(text))
    else:
        print("Нет такой функции")
