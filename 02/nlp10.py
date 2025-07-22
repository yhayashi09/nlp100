#ファイルの行数をカウントせよ。確認にはwcコマンドを用いよ。

with open("popular-names.txt", "r") as f:
    print(len(f.readlines()))

#wc -l popular-names.txt
#