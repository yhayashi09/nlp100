#テンプレートの内容を利用し、国旗画像のURLを取得せよ。（ヒント: MediaWiki APIのimageinfoを呼び出して、ファイル参照をURLに変換すればよい）

import gzip
import json
import re
import requests

def wikipedia_data(filename, title):
    with gzip.open(filename, "rt") as jawiki_file:
        for line in jawiki_file:
            item = json.loads(line)
            if item["title"] == title:
                return item["text"]
    return ""

def extract_basic_info(text):
    match = re.search(r'{{基礎情報 国(.*?)(\n)}}', text, re.DOTALL)
    template = match.group(1) if match else ""
    field_pattern = re.findall(r'\n\|(.*?)\s*=\s*(.*?)(?=\n\||\n$)', template, re.DOTALL)
    basic_info = {}
    for field, value in field_pattern:
        field = field.strip()
        value = value.strip()
        value = clean(value)
        basic_info[field] = value
    return basic_info


def clean(value):
    value = re.sub(r"('{2,5})(.*?)\1", r"\2", value)
    value = re.sub(r'\[\[[^|\]]+?\|([^|\]]+?)\]\]', r'\1', value) 
    value = re.sub(r'<.*?>', '', value)
    return value

def get_image_url(filename):
    S = requests.Session()
    URL = "https://ja.wikipedia.org/w/api.php"
    PARAMS = {
        "action": "query",
        "format": "json",
        "prop": "imageinfo",
        "titles": f"File:{filename}",
        "iiprop": "url"
    }
    R = S.get(url=URL, params=PARAMS)
    DATA = R.json()
    PAGES = DATA["query"]["pages"]
    for key, value in PAGES.items():
        return value["imageinfo"][0]["url"]

data = wikipedia_data("jawiki-country.json.gz", "イギリス")
basic_info = extract_basic_info(data)
flag_filename = basic_info.get("国旗画像")

print(get_image_url(flag_filename))