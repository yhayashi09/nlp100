#「メロスは激怒した。」の係り受け木を可視化せよ。

# 文節と係り先をリストで表現
relations = [
    ("メロスは", "激怒した。")
]

# 木っぽく表示する
for frm, to in relations:
    print(frm)
    print("  └──", to)