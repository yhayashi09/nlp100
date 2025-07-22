#“Hi He Lied Because Boron Could Not Oxidize Fluorine. New Nations Might Also Sign Peace Security Clause. Arthur King Can.”という文を単語に分解し、1, 5, 6, 7, 8, 9, 15, 16, 19番目の単語は先頭の1文字、それ以外の単語は先頭の2文字を取り出し、取り出した文字列から単語の位置（先頭から何番目の単語か）への連想配列（辞書型もしくはマップ型）を作成せよ。

sentence = "Hi He Lied Because Boron Could Not Oxidize Fluorine. New Nations Might Also Sign Peace Security Clause. Arthur King Can."
words = sentence.replace(".", "").split()  

word_dict = {}  

for i in range(len(words)):
    if i + 1 in [1, 5, 6, 7, 8, 9, 15, 16, 19]:
        word_dict[words[i][:1]] = i + 1  
    else:
        word_dict[words[i][:2]] = i + 1  

print(word_dict)

#for、取って来る、数字を得る