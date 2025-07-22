#ファイルの先頭N行だけを表示せよ。例えば、N=10として先頭10行を表示せよ。確認にはheadコマンドを用いよ。

n = 10

with open("popular-names.txt", "r") as f:
    lines = f.readlines()
    print("".join(lines[:n]))

#head -n 10 popular-names.txt
#for文