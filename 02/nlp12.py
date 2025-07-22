#ファイルの末尾N行だけを表示せよ。例えば、N=10として末尾10行を表示せよ。確認にはtailコマンドを用いよ。

n = 10
with open("popular-names.txt", "r") as f:
    lines = f.readlines()
    print("".join(lines[-n:]))

#tail -n 10 popular-names.txt
#