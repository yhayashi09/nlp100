#文章textに係り受け解析を適用し、係り元と係り先のトークン（形態素や文節などの単位）をタブ区切り形式ですべて抽出せよ。
#cabocha.txtにcabochaで解析した原文の情報があります。

with open('cabocha.txt') as f:
    lines = f.readlines()

# 文節の情報を入れるための箱をつくる
chunks = {}   # 係り先の番号を入れる
tokens = {}   # 文節ごとの形態素を入れる
now_chunk = -1  # 今の文節の番号

#1行ずつ
for line in lines:
    line = line.strip()
    
    # 文の終わりを見つけたら表示して、リセットする
    if line == 'EOS':
        for from_id in chunks:
            to_id = chunks[from_id]
            if to_id != -1:
                from_text = ''.join(tokens[from_id])
                to_text = ''.join(tokens[to_id])
                print(from_text, '\t', to_text)
        chunks.clear()
        tokens.clear()
        now_chunk = -1
        continue

    # 文節のはじまりだったら、係り先の情報を取る
    if line.startswith('*'):
        parts = line.split()
        now_chunk = int(parts[1])         # いまの文節ID
        link_chunk = int(parts[2][:-1])   # 係り先のID（Dを消す）
        chunks[now_chunk] = link_chunk
        tokens[now_chunk] = []
    else:
        # 形態素（単語など）を今の文節に追加する
        surface = line.split('\t')[0]
        tokens[now_chunk].append(surface)