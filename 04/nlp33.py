#文章textに係り受け解析を適用し、係り元と係り先のトークン（形態素や文節などの単位）をタブ区切り形式ですべて抽出せよ。
#cabocha.txtにcabochaで解析した原文の情報があります。

f = open("cabocha.txt", "r", encoding="utf-8")
lines = f.readlines()
f.close()

chunks = [] # 文節
links = [] # 係り元と係り先の情報
chunk = "" # どこにいるか

for line in lines:
    line = line.strip()
    if line.startswith("*"):
        if chunk != "":
            chunks.append(chunk)
            chunk = ""
        parts = line.split(" ")
        dst = parts[2][:-1]
        links.append(int(dst))
    elif line == "EOS":
        if chunk != "":
            chunks.append(chunk)
            chunk = ""
        for i in range(len(links)):
            if links[i] != -1:
                print(chunks[i] + "\t" + chunks[links[i]])
        chunks = []
        links = []
        chunk = ""
    else:
        word = line.split("\t")[0]
        chunk = chunk + word

#「* 0 1D」は0番目の文節が1番目の文節に係っている。文字列を綺麗にしてから、始まる行である「*」を見つけたら、単語を貯めるchunkに何が入っているかを確認。空でなければ前の単語とセットなので、追加。これで文節が保存される。その中でも「D」を削除してから整数に変換。係り先の番号を整数に変換して、linksリストに追加。「この文節はどこに係っているか」が記録される。次にもし「EOS」で終わっている場合終わり。全て出力するためにrange(len(links))を書いて、もしlinksが-1じゃなくて係り先が存在する場合にタブ区切りで出力。最後に初期化して次へ。