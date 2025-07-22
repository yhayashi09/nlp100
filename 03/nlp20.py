#Wikipedia記事のJSONファイルを読み込み、「イギリス」に関する記事本文を表示せよ。問題21-29では、ここで抽出した記事本文に対して実行せよ。

import gzip
import json

def wikipedia_data(filename, title):
  with gzip.open(filename, "r") as jawiki_file:
    for line in jawiki_file:
      item = json.loads(line)
      if item["title"] == title:
        return item["text"]
  return ""

data = wikipedia_data("jawiki-country.json.gz", "イギリス")
print(data) 

#Wikipediaの国別記事が圧縮されたJSONファイル
#タイトルが「イギリス」である記事を検索し、その本文を抽出・表示する。
#`gzip`モジュールを使って圧縮ファイルを読み込み、1行ごとに`json.loads`で辞書型に変換し、タイトルが一致する項目の"text"キーの内容（記事本文）を返す。見つからなかった場合は空文字。最後に、その本文を標準出力に表示しています。