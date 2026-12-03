import re
from datetime import datetime
dates = set()
with open("mailbox.txt", encoding="utf-8") as f:
    for line in f:
        if line.startswith("Date:"):
            m = re.search(r"(\d{1,2}) (\w{3}) (\d{4})", line)
            if m:
                d = datetime.strptime(" ".join(m.groups()), "%d %b %Y")
                dates.add(d)

with open("output.txt", "w", encoding="utf-8") as out:
    for d in sorted(dates):
        text = f"{d.strftime('%b')} {d.day}, {d.year}"
        out.write(text + "\n")
        print(text)
