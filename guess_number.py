import random


def play_number_guessing_game():
    secret = random.randint(1, 100)
    print('1から100までの数を当ててください！')
    attempts = 0

    while True:
        attempts += 1
        try:
            guess = int(input('予想した数: '))
        except ValueError:
            print('数字を入力してください。')
            continue

        if guess < secret:
            print('もっと大きいです。')
        elif guess > secret:
            print('もっと小さいです。')
        else:
            print(f'正解！{attempts}回で当てました。')
            break


if __name__ == '__main__':
    play_number_guessing_game()
