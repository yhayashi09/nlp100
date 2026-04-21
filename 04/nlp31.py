#文章textに含まれる動詞と、その原型をすべて表示せよ。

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

#全文表示
# print(tagger.parse(text))

nodes = tagger.parseToNode(text)
while nodes:
    features = nodes.feature.split(',')
    if features[0] == '動詞':
        print(nodes.surface, ':', features[6])
    nodes = nodes.next

#ノードごとに分けるとsurface、feature、nextの要素を持った情報たちが分かれて出てくる。その中でもfeatureは「品詞,品詞細分類1,品詞細分類2,品詞細分類3,活用型,活用形,原形,読み,発音」の様に出てくることを調べて知った。30ではノードが文章中に現れた動詞であるsurfaceを確認してから出してくるコードを書いたため、今回はそれに加えてsurfaceの原形である[6]も出してくるようなコードを書いた。