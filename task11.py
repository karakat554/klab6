import re
versions = set()
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        versions.update(re.findall(r"Cyrus (v[\d.]+)", line))

result = sorted(versions)
with open("output.txt", "w", encoding="utf-8") as out:
    for v in result:
        out.write(v + "\n")
        print(v)
