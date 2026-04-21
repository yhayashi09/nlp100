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
        node2.surface == "の" and features3[0] == "名詞"):
        reult = f"{node1.surface}の{node3.surface}"
        print(reult)

    node = node.next
    
#指定された名詞句を抽出するために、ノードを3つずつ見ていく必要があると考えた。1つ目を決めてからその次、その次と3つのノードをまとめて、1つ目と3つ目のノードが名詞で、2つ目のノードが「の」である場合に、その3つのノードを連結してreultに入れて表示するようにした。