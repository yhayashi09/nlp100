#2つの文字列「パトカー」と「タクシー」の文字を先頭から交互に連結し、文字列「パタトクカシーー」を得よ。

s1 = 'パトカー'
s2 = 'タクシー'
result = ''

for i in range(min(len(s1),len(s2))):
  result += s1[i] + s2[i]

print(result)

#for文を使ってs1とs2の文字列の同じ場所の文字を取り出し、resultという変数に順番に足していく
#短い方の文字数に合わせる

#zipの書き方
result2 = ''.join(a + b for a , b in zip(s1, s2))
print(result2)