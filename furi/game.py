#from .core import judge, make_secret

import random

def play_game():
    # 1から100の間でランダムな数字を1つ決める
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 6

    print("=========================================")
    print(" 🎮 数当てミニゲーム (1 〜 100) 🎮")
    print(f" {max_attempts}回以内に正解の数字を当ててね！")
    print("=========================================")

    while attempts < max_attempts:
        try:
            # プレイヤーに入力を促す
            guess = int(input(f"\n[{attempts + 1}/{max_attempts}回目] 予想する数字を入力してね: "))
        except ValueError:
            print("⚠️ 数字を入力してね！")
            continue

        attempts += 1

        # 判定
        if guess < secret_number:
            print("⬆️ もっと【大きい】よ！")
        elif guess > secret_number:
            print("⬇️ もっと【小さい】よ！")
        else:
            print(f"\n🎉 おめでとう！！ {attempts}回目で大正解！ 🥳")
            break
    else:
        print(f"\n💀 ゲームオーバー...！ 正解は【{secret_number}】でした。")

'''
def play(digits=None):

    # ===== ① 開始時に足す（難易度・あいさつ など）: ここに書く =====
    explain_rules()

    # 桁数を尋ねるため、デフォルトはNoneにしておく
    if digits is None:
        while True:
            text = input("予想する数字の桁数を決めます\n1 から 10 までの数字で入力してね > ").strip()
            if text.isdigit() and 1 <= int(text) <= 10:
                digits = int(text)
                break
            print("1 から 10 までの数字で入力してね")

    secret = make_secret(digits)
    print(f"Hit & Blow（{digits} 桁・重複なし）")

    # sound.py から SoundEmitter を読み込んでインスタンス化(効果音)
    from .sound import SoundEmitter
    se = SoundEmitter()

    tries = 0

    while True:
        # ===== 変更ここから: input() の代わりに1文字ずつ読み取る =====
        import sys
        import msvcrt

        print("予想 > ", end="", flush=True)
        guess = ""
        while True:
            # 1文字入力されるまで待機（Enter不要）
            char = msvcrt.getwch()

            # Ctrl+C (ASCIIコード: \x03) が押されたらプログラムを強制終了する
            if char == '\x03':
                raise KeyboardInterrupt

            # Enterキーが押されたら入力確定してループを抜ける
            elif char in ('\r', '\n'):
                print()
                break
            
            # Backspaceキーで1文字削除（削除時もwhooshを鳴らす）
            elif char == '\x08':
                if len(guess) > 0:
                    guess = guess[:-1]
                    # 画面上の文字を消す（バックスペース、空白、バックスペース）
                    sys.stdout.write('\b \b')
                    sys.stdout.flush()
                    se.whoosh()
                continue
            
            # 入力された文字が数字ならbeep、それ以外(abcなど)ならwhoosh
            if char.isdigit():
                se.beep()
            else:
                se.whoosh()
            
            guess += char
            sys.stdout.write(char)
            sys.stdout.flush()
            
        guess = guess.strip()
        # ===== 変更ここまで =====

        # ===== ② 入力コマンドに足す（ヒント など）: ここに書く（import もここに） =====

        se.beep()

        tries += 1
        hit, blow = judge(secret, guess)
        import time
        is_final = (hit == digits)
        if is_final:
            print("  Hit=", end="", flush=True)
            time.sleep(0.8)
            print(f"{hit}  Blow={blow}")
        else:
            print("  Hit=", end="", flush=True)
            time.sleep(0.8)
            print(f"{hit}", end="", flush=True)
            time.sleep(0.8)
            print("  Blow=", end="", flush=True)
            time.sleep(0.8)
            print(f"{blow}")
        if hit == digits:
            # ===== ③ 勝利時に足す（スコア・履歴 など）: ここに書く =====
            from .review import PerformanceReviewer

            print(f"正解！ {tries} 回で当たり（答え {secret}）")
            reviewer = PerformanceReviewer()
            print(reviewer.make_message(digits, tries))
            break
'''