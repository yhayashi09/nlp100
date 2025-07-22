#記事中に含まれるセクション名とそのレベル（例えば”== セクション名 ==”なら1）を表示せよ。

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

def sections_level(text):
    pattern = re.findall(r'(={2,})\s*(.*?)\s*\1', text)
    result = []
    for level, name in pattern:
      result.append((name, len(level) - 1))
    return result

data = wikipedia_data("jawiki-country.json.gz", "イギリス")
sections = sections_level(data)
for name, level in sections:
    print(f" {name}：{level}")

#記事中に含まれるセクション名とそのレベル（例えば”== セクション名 ==”なら1）を表示するコードです。
#`re.findall()` を用いて `== セクション名 ==` などの形式にマッチするセクション見出しをすべて抽出します。このとき、`=` の数から見出しのレベルを判断し、レベル1として表示するために `len(level) - 1` を計算しています。抽出したセクション名とその対応するレベルをペアとしてリスト化し、順に出力します。

#(={2,})      2個以上の連続した「=」
#\s*          任意の空白文字（スペース、タブなど）0個以上
#(.*?)        セクション名（最短一致）
#\s*          任意の空白文字（見出し名の後のスペース除去）
#\1           最初の「=の繰り返し」と同じ文字列で終わる