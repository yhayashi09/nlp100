#和集合と積集合と差集合

from nlp05 import n_gram

s1 = "paraparaparadise"
s2 = "paragraph"

#def n_gram(seq, n):
#    return {seq[i:i+n] for i in range(len(seq)-n+1)}

X = set(n_gram(s1,2))
Y = set(n_gram(s2,2))

print(X)
print(Y)
print(X | Y)
print(X & Y)
print(X - Y)
print("se" in X)
print("se" in Y)

#