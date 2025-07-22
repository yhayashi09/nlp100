#ファイルを行単位でランダムに並び替えよ（注意: 各行の内容は変更せずに並び替えよ）。同様の処理をshufコマンドで実現せよ。

import random

with open("popular-names.txt", "r") as f:
    lines = f.readlines()
random.shuffle(lines)

print("".join(lines[:3]))

#shuf popular-names.txt | head -n 3