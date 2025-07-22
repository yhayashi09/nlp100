#「メロスは激怒した。」の係り受け木を可視化せよ。

# cabocha.txt を開いて行ごとに読む
with open('cabocha.txt', encoding='utf-8') as f:
    lines = f.readlines()

# 文節番号ごとの係り先を入れる箱
target = {}
# 文節ごとの単語（表層）を入れる箱
token = {}
# 今どの文節にいるかを記録する変数（-1は未定）
now_chunk = -1

# 1行ずつ処理する
for line in lines:
    line = line.strip()

    if line == 'EOS':
        # 文の終わり → 係り元と係り先を表示する
        for from_id in target:
            to_id = target[from_id]
            if to_id != -1:
                from_text = ''.join(token[from_id])
                to_text = ''.join(token[to_id])
                print(from_text, '\t', to_text)

        # 次の文のために初期化する
        target.clear()
        token.clear()
        now_chunk = -1
        continue

    if line.startswith('*'):
        # 文節行だった場合（例: * 0 1D ...）
        parts = line.split()
        now_chunk = int(parts[1])           # この文節の番号
        to_chunk = int(parts[2].rstrip('D'))# 係り先の番号（Dは削除）
        target[now_chunk] = to_chunk
        token[now_chunk] = []
    else:
        # 通常の形態素行 → 表層を追加
        surface = line.split('\t')[0]
        token[now_chunk].append(surface)