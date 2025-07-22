#1列目の文字列の異なり（文字列の種類）を求めよ。確認にはcut, sort, uniqコマンドを用いよ。

unique = set()

with open("popular-names.txt", "r") as f:
    for line in f:
        unique.add(line.split()[0]) 

print("\n".join(unique))

#cut -f1 popular-names.txt | sort | uniq