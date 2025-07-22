#記事のカテゴリ名を（行単位ではなく名前で）抽出せよ。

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

def category_names(text):
    categories = re.findall(r'\[\[Category:(.*?)\]\]', text)
    result = []
    for category in categories:
        name = category.split("|")[0] 
        result.append(name)
    return result

data = wikipedia_data("jawiki-country.json.gz", "イギリス")
names = category_names(data)

for category in names:
    print(category)

#記事のカテゴリ名を（行全体ではなく）名前だけを抽出するコードです。
#その後、`|` でカテゴリ名と*に分け、[0]のカテゴリ名のみを取り出してリスト化しています。最後に、抽出されたカテゴリ名を1つずつ表示。
