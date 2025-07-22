#“Now I need a drink, alcoholic of course, after the heavy lectures involving quantum mechanics.”という文を単語に分解し、各単語の（アルファベットの）文字数を先頭から出現順に並べたリストを作成せよ。

text = "Now I need a drink, alcoholic of course, after the heavy lectures involving quantum mechanics."
word_list = text.replace(",", "").replace(".", "").split()  
words = [len(word) for word in word_list] #書き方
print(words)

#分解してかけるように