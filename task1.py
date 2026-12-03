accounts = set()
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        if line.startswith("From:"):
            email = line.split()[1]
            accounts.add(email.split("@")[0])

result = sorted(accounts)
with open("output.txt", "w", encoding="utf-8") as out:
    for a in result:
        out.write(a + "\n")
        print(a)
