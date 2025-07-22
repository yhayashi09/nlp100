#文章textに含まれる動詞をすべて表示せよ。

import MeCab
tagger = MeCab.Tagger(r'-r /etc/mecabrc')

text = """
メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。
"""

# print(tagger.parse(text))

nodes = tagger.parseToNode(text)
while nodes:
  if nodes.feature.split(',')[0] == '動詞':
    print(nodes.surface)
  nodes = nodes.next