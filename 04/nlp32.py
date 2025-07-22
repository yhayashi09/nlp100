#文章textにおいて、2つの名詞が「の」で連結されている名詞句をすべて抽出せよ。

import MeCab

tagger = MeCab.Tagger(r'-r /etc/mecabrc')
tagger.parse('')

text = """メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。"""

node = tagger.parseToNode(text)

while node and node.next and node.next.next:
    node1 = node
    node2 = node.next
    node3 = node.next.next

    features1 = node1.feature.split(',')
    features2 = node2.feature.split(',')
    features3 = node3.feature.split(',')

    if (features1[0] == "名詞" and
        node2.surface == "の" and features2[0] == "助詞"  and features3[0] == "名詞"):
        phrase = f"{node1.surface}の{node3.surface}"
        print(phrase)

    node = node.next