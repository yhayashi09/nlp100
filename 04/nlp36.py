#まず、第3章の処理内容を参考に、Wikipedia記事からマークアップを除去し、各記事のテキストを抽出せよ。そして、コーパスにおける単語（形態素）の出現頻度を求め、出現頻度の高い20語とその出現頻度を表示せよ。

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
            base = surface
            if len(feature) >= 7 and feature[6] not in ("", "*"):
                base = feature[6]
            if not re.search(r'\w', base):
                node = node.next
                continue
            word_counter[base] += 1
            node = node.next

for word, count in word_counter.most_common(20):
    print(f"{word}: {count}")