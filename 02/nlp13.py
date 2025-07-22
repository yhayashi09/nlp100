#ファイルの先頭10行に対して、タブ1文字につきスペース1文字に置換して出力せよ。
#確認にはsedコマンド、trコマンド、もしくはexpandコマンドなどを用いよ。

n = 10

with open("popular-names.txt", "r") as f:
    for line in f.readlines()[:n]:
        print(line.replace("\t", " ").strip())

#head -10 popular-names.txt | sed 's/\t/ /'
#