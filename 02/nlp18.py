#1列目の文字列の出現頻度を求め、出現頻度と名前を出現頻度の多い順に並べて表示せよ。確認にはcut, uniq, sortコマンドを用いよ。

name_list = [] 

with open("popular-names.txt", "r") as f:
    for line in f:
        name_list.append(line.split()[0]) 

unique_names = set(name_list) 
name_counts = [(name, name_list.count(name)) for name in unique_names] 

for i in range(len(name_counts)):
    for j in range(i + 1, len(name_counts)):
        if name_counts[i][1] < name_counts[j][1]:  
            name_counts[i], name_counts[j] = name_counts[j], name_counts[i]  

for name, count in name_counts:
    print(f"{name} {count}")

#cut -f1 popular-names.txt | sort | uniq -c | sort -nr