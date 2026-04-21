#コーパスにおける名詞の出現頻度を求め、出現頻度の高い20語とその出現頻度を表示せよ。

import gzip
import json
import re
import MeCab
from collections import Counter

tagger = MeCab.Tagger(r'-r /etc/mecabrc -d /usr/lib/x86_64-linux-gnu/mecab/dic/mecab-ipadic-neologd')
tagger.parse('') 

def clean_markup(text):
    text = re.sub(r"'{2,}", "", text) 
    text = re.sub(r"\[\[([^|\]]+?\|)?([^\]]+?)\]\]", r"\2", text)
    text = re.sub(r"\{\{lang\|[^\|]+\|([^\}]+)\}\}", r"\1", text)
    text = re.sub(r"\{\{仮リンク\|([^\|]+)\|[^\|]+\|[^\}]+\}\}", r"\1", text)
    text = re.sub(r"\{\{[^\}]+\}\}", "", text)
    text = re.sub(r"\[\[(ファイル|画像):[^\]]+\]\]", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"http[s]?://\S+", "", text)
    text = re.sub(r"[|=*{}[\]<>]", "", text)
    return text

word_counter = Counter()

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as json_f:
    for line in json_f:
        article = json.loads(line)
        text = clean_markup(article["text"])
        node = tagger.parseToNode(text)
        while node:
            surface = node.surface
            feature = node.feature.split(",")
            if feature[0] == "名詞" and feature[1] not in ["数", "非自立", "接尾"] and surface != "":
                word_counter[surface] += 1
            node = node.next

for word, count in word_counter.most_common(20):
    print(f"{word}: {count}")

#第3章の26のコードを参考に、Wikipedia記事からマークアップを除去するclean_markup関数を定義し指定されたパターンにマッチする部分を置換。出現頻度を数えるcounterを作成。次に、gzipで圧縮されたjawiki-country.json.gzを開き、1行ずつ読み込んでJSON形式のデータを辞書型に変換し、記事本文を取り出してclean_markup関数でマークアップを除去。名詞のみをカウントするように。Counterクラスを用いて単語の出現頻度を集計し、most_commonメソッドで出現頻度の高い20語とその出現頻度を表示した。