#与えられた文字列の各文字を、以下の仕様で変換する関数cipherを実装せよ。英小文字ならば (219 - 文字コード) のASCIIコードに対応する文字に置換、その他の文字はそのまま出力、この関数を用い、英語のメッセージを暗号化・復号化せよ。

def cipher(text):
    word_list = []
    for i in range(len(text)):
        if text[i].islower():
            word_list.append(chr(219 - ord(text[i])))
        else:
            word_list.append(text[i])
    return "".join(word_list)

encrypted = cipher("Hello, world!")
print(encrypted)

decrypted = cipher(encrypted)
print(decrypted)

#