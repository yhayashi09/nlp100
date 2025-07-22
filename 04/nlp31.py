#文章textに含まれる動詞と、その原型をすべて表示せよ。

import MeCab

tagger = MeCab.Tagger(r'-r /etc/mecabrc')
tagger.parse('')

text = """
メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。
"""

node = tagger.parseToNode(text)

verbs = []

while node:
    features = node.feature.split(',')
    if features[0] == '動詞':
        surface = node.surface
        base_form = features[6]
        verbs.append((surface, base_form))
    node = node.next

for surface, base in verbs:
    print(f"{surface},{base}")