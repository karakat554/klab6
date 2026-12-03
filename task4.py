domains = set()
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        if line.startswith("From:"):
            email = line.split()[1]
            domains.add(email.split("@")[1])

result = sorted(domains)
with open("output.txt", "w", encoding="utf-8") as out:
    for d in result:
        out.write(d + "\n")
        print(d)
