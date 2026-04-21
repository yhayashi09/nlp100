#コーパスにおける単語の出現頻度順位を横軸、その出現頻度を縦軸として、両対数グラフをプロットせよ。

import json
import numpy as np
import gzip
import re
import MeCab
import matplotlib.pyplot as plt
from collections import Counter

tagger = MeCab.Tagger(r'-r /etc/mecabrc -d /usr/lib/x86_64-linux-gnu/mecab/dic/mecab-ipadic-neologd')
tagger.parse('')

def clean(text):
    text = re.sub(r"'{2,}", "", text)
    text = re.sub(r"\[\[.*?\|?(.*?)\]\]", r"\1", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"\{\{.*?\}\}", "", text)
    return text

word_counter = Counter()

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)
        text = clean(article["text"])

        node = tagger.parseToNode(text)
        while node:
            surface = node.surface
            if surface != "":
                word_counter[surface] += 1
            node = node.next

frequencies = [count for word, count in word_counter.most_common()]
ranks = np.arange(1, len(frequencies) + 1)

plt.figure(figsize=(8, 6))
plt.loglog(ranks, frequencies, marker=".")
plt.xlabel("Word Rank")
plt.ylabel("Word Frequency")
plt.grid(True, which="both", linestyle="--", linewidth=0.5)
plt.tight_layout()
plt.show()
plt.savefig("nlp39.png")

#日本語の