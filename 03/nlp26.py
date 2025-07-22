#25の処理時に、テンプレートの値からMediaWikiの強調マークアップ（弱い強調、強調、強い強調のすべて）を除去してテキストに変換せよ（参考: マークアップ早見表）。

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

def extract_basic_info(text):
    match = re.search(r'{{基礎情報 国(.*?)\n}}', text, re.DOTALL)
    if match:
        template = match.group(1)
    else:
        template = ""
    field_pattern = re.findall(r'\n\|(.*?)\s*=\s*(.*?)(?=\n\||\n$)', template, re.DOTALL)
    basic_info = {}
    for field, value in field_pattern:
        field = field.strip()
        value = value.strip()
        value = remove_emphasis(value)
        basic_info[field] = value
    return basic_info

def remove_emphasis(value):
    value = re.sub(r"('{2,5})(.*?)\1", r"\2", value)
    return value

data = wikipedia_data("jawiki-country.json.gz", "イギリス")
basic_info_dict = extract_basic_info(data)

print(basic_info_dict)