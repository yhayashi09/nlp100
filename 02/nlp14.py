#ファイルの先頭10行に対して、各行の1列目だけを抜き出して表示せよ。確認にはcutコマンドなどを用いよ。

n = 10
lines = []
with open("popular-names.txt", "r") as f:
    for line in f.readlines()[:n]:
        lines.append(line.split("\t")[0])

print("\n".join(lines))

#head -n 10 popular-names.txt | cut -f1