# Завдання 1
# Напишіть гру «Wordy». Є загадане комп’ютером
# слово з 5-ти літер, здача користувача вгадати його.
# Користувач по черзі вводить свої варіанти відповіді
# після чого показується статистика:
# ● скільки літер правильні і стоять в правильному
# місці
# ● скільки літер правильні, але стоять в
# неправильному місці
# Гра продовжується поки користувач не вгадає слово,
# або не введе END(в цьому випадку показати загадане
# слово. Приклад вибору випадкового слова


import random

words = [
    "кавун",
    "слива",
    "лимон",
    "книга",
    "ручка",
    "екран",
]

secret_word = random.choice(words)

print("Гра «Wordy» розпочалась! Вгадайте слово з 5 літер або введіть END для виходу.")

while True:
    guess = input("Ваш варіант: ").strip().lower()

    if guess == "end":
        print(f"Гру завершено. Загадане слово: {secret_word}")
        break

    if len(guess) != 5:
        print("Потрібно ввести слово рівно з 5 літер.")
        continue

    if guess == secret_word:
        print(f"Вітаємо! Ви вгадали слово: {secret_word}")
        break

    exact_matches = 0
    remaining_secret = []
    remaining_guess = []

    for i in range(len(secret_word)):
        if guess[i] == secret_word[i]:
            exact_matches += 1
        else:
            remaining_secret.append(secret_word[i])
            remaining_guess.append(guess[i])

    misplaced_matches = 0
    for ch in remaining_guess:
        if ch in remaining_secret:
            misplaced_matches += 1
            remaining_secret.remove(ch)

    print(
        f"Правильних літер на своєму місці: {exact_matches}, правильних літер не на своєму місці: {misplaced_matches}"
    )
