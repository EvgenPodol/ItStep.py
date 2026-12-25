# Start


def print_board(board):
    print("\n")
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i + 1]} | {board[i + 2]} ")
        if i < 6:
            print("---+---+---")
    print("\n")


def check_win(board, player):
    win_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),  # горизонталі
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),  # вертикалі
        (0, 4, 8),
        (2, 4, 6),  # діагоналі
    ]
    return any(
        board[a] == board[b] == board[c] == player for a, b, c in win_combinations
    )


def play_game():
    score = {"X": 0, "O": 0, "draw": 0}
    starting_player = "X"

    print("Ласкаво просимо до хрестиків-нуликів!")
    print("Щоб зробити хід, введіть номер клітинки від 1 до 9.")

    while True:
        board = [str(i) for i in range(1, 10)]
        current_player = starting_player
        moves = 0

        while True:
            print_board(board)

            raw_move = input(
                f"Хід гравця {current_player}. Оберіть клітинку (1-9): "
            ).strip()
            if not raw_move.isdigit():
                print("Помилка: потрібно ввести саме число.")
                continue

            move = int(raw_move) - 1
            if move < 0 or move > 8:
                print("Помилка: введіть число від 1 до 9.")
                continue
            if board[move] in ("X", "O"):
                print("Ця клітинка вже зайнята! Спробуйте іншу.")
                continue

            board[move] = current_player
            moves += 1

            if check_win(board, current_player):
                print_board(board)
                print(f"Вітаю! Переміг гравець {current_player}!")
                score[current_player] += 1
                break

            if moves == 9:
                print_board(board)
                print("Нічия!")
                score["draw"] += 1
                break

            current_player = "O" if current_player == "X" else "X"

        print(f"Рахунок: X — {score['X']} | O — {score['O']} | Нічиї — {score['draw']}")

        again = input("Зіграти ще раз? (так/ні): ").strip().lower()
        if again not in ("так", "т", "y", "yes", "д", "да"):
            print("Дякуємо за гру! Фінальний рахунок:")
            print(f"X — {score['X']}, O — {score['O']}, Нічиї — {score['draw']}")
            break

        starting_player = "O" if starting_player == "X" else "X"


if __name__ == "__main__":
    play_game()
