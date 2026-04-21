#日本に関する記事における名詞のTF・IDFスコアを求め、TF・IDFスコア上位20語とそのTF, IDF, TF・IDFを表示せよ。

import gzip
import json
import re
import MeCab
from collections import Counter
import math

tagger = MeCab.Tagger(r'-r /etc/mecabrc -d /usr/lib/x86_64-linux-gnu/mecab/dic/mecab-ipadic-neologd')
tagger.parse('') 

def clean_markup(text):
    text = re.sub(r"'{2,}", "", text) 
    text = re.sub(r"\[\[([^|\]]+?\|)?([^\]]+?)\]\]", r"\2", text)
    text = re.sub(r"\{\{lang\|[^\|]+\|([^\}]+)\}\}", r"\1", text)
    text = re.sub(r"\{\{仮リンク\|([^\|]+)\|[^\|]+\|[^\}]+\}\}", r"\1", text)
    text = re.sub(r"\{\{[^\}]+\}\}", "", text)
    text = re.sub(r"\[\[(ファイル|画像):[^\]]+\]\]", "", text)
    text = re.sub(r"<.*?>", "", text)
    text = re.sub(r"http[s]?://\S+", "", text)
    text = re.sub(r"[|=*{}[\]<>]", "", text)
    return text


docs = []
target_counter = None
total_docs = 0

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as json_f:
    for line in json_f:
        article = json.loads(line)
        title = article.get("title", "")
        text = clean_markup(article.get("text", ""))
        node = tagger.parseToNode(text)
        nouns = []
        while node:
            surface = node.surface
            feature = node.feature.split(",")
            if feature[0] == "名詞" and feature[1] not in ["数", "非自立", "接尾"] and surface != "":
                nouns.append(surface)
            node = node.next
        if nouns:
            cnt = Counter(nouns)
            docs.append(cnt)
            total_docs += 1
            if title == "日本":
                target_counter = cnt

if target_counter is None:
    print("タイトルが'日本'の記事が見つかりませんでした。")
else:
    df = {}
    for term in target_counter.keys():
        df_count = sum(1 for d in docs if term in d)
        df[term] = df_count

    tf_idf_scores = {}
    for term, tf in target_counter.items():
        idf = math.log(total_docs / df[term]) if df[term] > 0 else 0.0
        tf_idf = tf * idf
        tf_idf_scores[term] = (tf, idf, tf_idf)

    top20 = sorted(tf_idf_scores.items(), key=lambda x: x[1][2], reverse=True)[:20]
    for term, (tf, idf, tfidf) in top20:
        print(f"{term}\tTF={tf}\tIDF={idf:.6f}\tTF-IDF={tfidf:.6f}")

# 日本語Wikipediaの国別記事データ（jawiki-country.json.gz）を対象に、「日本」というタイトルの記事に出現する名詞のTF-IDFスコアを計算し、重要度の高い上位20語を表示する処理です。具体的には、まず各記事の本文からWiki記法などのマークアップを除去し、MeCabで名詞だけを抽出して文書ごとの単語頻度（TF）を数えます。そして「日本」記事に登場する名詞について、他の国記事にどれだけ登場するか（文書頻度DF）を調べ、TFとIDF（逆文書頻度）を掛け合わせたTF-IDFスコアを算出します。最後にそのスコアが高い順に20語を表示することで、「日本」記事に特有で重要な名詞を抽出しています。TFはその記事内での出現回数、IDFは他記事での希少性を示し、TF-IDFはその語の「日本」記事における特徴語としての重要度を表します。