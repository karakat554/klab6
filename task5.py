scores = set()
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        if line.startswith("X-DSPAM-Confidence:"):
            scores.add(float(line.split(":")[1]))

result = sorted(scores)
with open("output.txt", "w", encoding="utf-8") as out:
    for s in result:
        out.write(str(s) + "\n")
        print(s)
