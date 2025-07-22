#文字列「パタトクカシーー」の2, 4, 6, 8文字目を取り出し、それらを連結した文字列を得よ。
s1 = 'パトカ―'
s2 = 'タクシー'
result = ''
word = ''

for i in range(min(len(s1), len(s2))):
    result += s1[i] + s2[i]

for i in range(1,9,2):
  word += result[i]

print(word)

#文字数スライス
s = "パタトクカシーー"
print(s[1::2])  # 「タクシー」