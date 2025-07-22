#文字列”stressed”の文字を逆に（末尾から先頭に向かって）並べた文字列を得よ。

word = "stressed"
result = ""

for text in word:
  result = text + result

print(result)

#スライス
print(word[::-1])