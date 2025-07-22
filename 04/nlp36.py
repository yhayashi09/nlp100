#まず、第3章の処理内容を参考に、Wikipedia記事からマークアップを除去し、各記事のテキストを抽出せよ。そして、コーパスにおける単語（形態素）の出現頻度を求め、出現頻度の高い20語とその出現頻度を表示せよ。

import gzip
import json
import re
import MeCab

# MeCab（分かち書き）の準備
tagger = MeCab.Tagger(r'-r /etc/mecabrc')

# 単語の頻度を記録するための辞書
word_freq = {}

# Wikipediaデータ（gzip）を読み込む
with gzip.open('jawiki-country.json.gz', 'rt') as f:
    for line in f:
        data = json.loads(line)
        text = data.get('text', '')

        # マークアップを削除
        text = re.sub(r'\[\[.*?\]\]', '', text)
        text = re.sub(r'\{\{.*?\}\}', '', text)
        text = re.sub(r'<.*?>', '', text)
        text = re.sub(r"'''|''", '', text)

        # 分かち書きして単語を取り出す
        words = tagger.parse(text).strip().split()

        # 単語の出現回数を数える
        for word in words:
            if word in word_freq:
                word_freq[word] += 1
            else:
                word_freq[word] = 1

# 出現頻度が高い順に並べる
sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)

# 上位20語を表示
for word, count in sorted_words[:20]:
    print(f"{word}: {count}")
  