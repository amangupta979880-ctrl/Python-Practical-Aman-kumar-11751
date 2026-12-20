# Name: Aman kumar
# Roll Number: 11751
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
import re

folder = Path(__file__).parent
events = [
    ("INFO", "User login successful"),
    ("WARNING", "Server memory usage high"),
    ("INFO", "Server request completed"),
    ("ERROR", "Database request failed"),
    ("INFO", "Database connection restored"),
]
start = datetime(2026, 1, 1, 9)
with (folder / "server.log").open("w") as log:
    for i in range(25):
        level, message = events[i % len(events)]
        print(start + timedelta(minutes=i), level, message, file=log)

with (folder / "server.log").open() as log:
    text = log.read()
lines = text.splitlines()
levels = Counter(line.split()[2] for line in lines)
words = Counter(re.findall("[a-z]+", text.lower()))
with (folder / "report.txt").open("w") as report:
    print("SERVER LOG SUMMARY", file=report)
    print("Lines:", len(lines), "Words:", len(text.split()), "Characters:", len(text), file=report)
    for level, count in levels.items():
        print(f"{level}: {count}", file=report)
    print("Top five alphabetic words:", file=report)
    for word, count in words.most_common(5):
        print(f"{word}: {count}", file=report)
with (folder / "audit.txt").open("a") as audit:
    print(datetime.now().isoformat(timespec="seconds"), "Report generated", file=audit)
print((folder / "report.txt").read_text())
