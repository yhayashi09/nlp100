#与えられたシーケンス（文字列やリストなど）からn-gramを作る関数を作成せよ。この関数を用い、”I am an NLPer”という文から文字tri-gram、単語bi-gramを得よ。

text = "I am an NLPer"
def n_gram(seq, n):
    return [seq[i:i+n] for i in range(len(seq)-n+1)]

tri_gram = n_gram(text, 3)
bi_gram = n_gram(text.split(), 2)

print(tri_gram)
print(bi_gram)

#