#記事中に含まれる「基礎情報」テンプレートのフィールド名と値を抽出し、辞書オブジェクトとして格納せよ。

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
        basic_info[field] = value #フィールド名に対して、値を登録
    return basic_info

data = wikipedia_data("jawiki-country.json.gz", "イギリス")
basic_info_dict = extract_basic_info(data)

print(basic_info_dict)

#記事中に含まれる「基礎情報」テンプレートのフィールド名と値を抽出し、辞書オブジェクトとして格納するコードです。
#まず、 `{{基礎情報 国` から始まり `}}` で終わるテンプレート全体を対象に検索します（改行を含めて一致させるために `re.DOTALL` を使用）。そのテンプレート内部から、`\n|フィールド名 = 値` の形にマッチするすべての行を取得し、フィールド名と値をセットで辞書に格納しています。結果として、「通貨 : ポンド」や「首相 : リシ・スナク」のように、各項目がキーと値のペアとして抽出されます。