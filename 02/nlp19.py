#3列目の数値の逆順でファイルの各行を整列せよ（注意: 各行の内容は変更せずに並び替えよ）。同様の処理をsortコマンドで実現せよ。

with open("popular-names.txt", "r") as f:
    lines = [line.strip() for line in f] 

for i in range(len(lines)):
    for j in range(i + 1, len(lines)):
        if int(lines[i].split()[2]) < int(lines[j].split()[2]): 
            lines[i], lines[j] = lines[j], lines[i]

for line in lines:
    print(line.strip())

#sort -k3,3nr popular-names.txt