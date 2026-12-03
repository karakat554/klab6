counts = []
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        if line.startswith("From "):
            counts.append(0)
        if counts:
            counts[-1] += 1

with open("output.txt", "w", encoding="utf-8") as out:
    out.write("Total emails: " + str(len(counts)) + "\n")
    print("Total emails:", len(counts))
    for i, c in enumerate(counts, 1):
        out.write(f"Email {i}: {c} lines\n")
        print(f"Email {i}: {c} lines")
