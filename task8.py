import re
ids = set()
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        ids.update(re.findall(r"ESMTP id (\w+)", line))

result = sorted(ids)
with open("output.txt", "w", encoding="utf-8") as out:
    for i in result:
        out.write(i + "\n")
        print(i)
