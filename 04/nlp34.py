#文章textにおいて、「メロス」が主語であるときの述語を抽出せよ。

f = open("cabocha.txt", "r", encoding="utf-8")
lines = f.readlines()
f.close()

chunks = []
links = [] 
chunk = ""

for line in lines:
    line = line.strip()
    if line.startswith("*"):
        if chunk != "":
            chunks.append(chunk)
            chunk = ""
        parts = line.split(" ")
        dst = parts[2][:-1]
        links.append(int(dst))
    elif line == "EOS":
        if chunk != "":
            chunks.append(chunk)
            chunk = ""
        for i in range(len(links)):
            if "メロス" in chunks[i] and links[i] != -1:
                print(chunks[i], "・", chunks[links[i]])
        chunks = []
        links = []
        chunk = ""
    else:
        word = line.split("\t")[0]
        chunk = chunk + word

#「メロス」が主語である文節を見つけ、その文節が係っている文節を表示するようにした。33と途中までは一緒。chunks[i]に「メロス」が含まれているかをinで確認し、もし含まれていればその文節と、その文節が係っている文節（links[i]）を表示するようにした。