#記事中でカテゴリ名を宣言している行を抽出せよ。

import gzip
import json
import re

def wikipedia_data(filename, title):
    with gzip.open(filename, "r") as jawiki_file:
        for line in jawiki_file:
            item = json.loads(line)
            if item["title"] == title:
                return item["text"]
    return ""

def categories_line(text):
    return re.findall(r'\[\[Category:.*\]\]', text) #findall:文字列の中から正規表現にマッチするすべての部分文字列を検索し、リストとして返す

data = wikipedia_data("jawiki-country.json.gz", "イギリス")
categories = categories_line(data)
for category in categories:
    print(category)

#記事中でカテゴリ名を宣言している行を抽出するコードです。
#まず、Wikipediaの圧縮JSONファイルから、タイトルが「イギリス」である記事本文を取得します。
#その後、 `\[\[Category:.*\]\]` を使って、本文中に記述されているカテゴリ宣言（`[[Category:○○]]` という形式）をすべて抽出します。
#抽出されたカテゴリ行は `for` 文で1つずつ表示します