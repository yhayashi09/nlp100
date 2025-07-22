#記事から参照されているメディアファイルをすべて抜き出せ。

import gzip
import json
import re

def wikipedia_data(filename, title):
    with gzip.open(filename, "rt") as jawiki_file:
        for line in jawiki_file:
            item = json.loads(line)
            if item["title"] == title:
                return item["text"]
    return ""

def media_files(text):
    matches = re.findall(r'\[\[ファイル:(.*?)\]\]', text)
    result = []
    for match in matches:
        filename = match.split("|")[0]
        result.append(filename)
    return result

data = wikipedia_data("jawiki-country.json.gz", "イギリス")
media_files = media_files(data)
for media in media_files:
    print(media)

#記事から参照されているメディアファイルをすべて抜き出すコードです。
# `\[\[ファイル:(.*?)\]\]` を用いて `[[ファイル:〜]]` 形式で埋め込まれたメディアファイルをすべて抽出しています。`split("|")[0]` によって純粋なファイル名のみを取り出しています。抽出された各メディアファイル名を1つずつ表示する。