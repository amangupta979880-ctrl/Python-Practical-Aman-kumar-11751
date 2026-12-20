# Name: Aman kumar
# Roll Number: 11751
# Unit: 1
# Question Number: 1.2

import re

text = input("Enter a paragraph: ")
password = input("Candidate password (use a sample): ")
words = re.findall(r"\w+", text)
print("Words:", len(words))
print("Sentences:", sum(bool(s.strip()) for s in re.split(r"[.!?]+", text)))
for label, test in [("Uppercase", str.isupper), ("Lowercase", str.islower),
                    ("Digits", str.isdigit), ("Spaces", str.isspace),
                    ("Symbols", lambda c: not c.isalnum() and not c.isspace())]:
    print(label, sum(test(c) for c in text))
print("Palindromes:", [w for w in words if w.lower() == w[::-1].lower()])
print("Reversed words:", " ".join(w[::-1] for w in words))
print("Masked preview:", " ".join(w[:1] + "*" * (len(w)-1) for w in text.split()))

rules = {
    "At least 10 characters": len(password) >= 10,
    "Mixed case": any(map(str.isupper, password)) and any(map(str.islower, password)),
    "Digit": any(map(str.isdigit, password)),
    "Symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "No spaces": not any(map(str.isspace, password)),
}
for rule, passed in rules.items():
    print(rule, "PASS" if passed else "FAIL")
print("Strength:", sum(rules.values()), "/ 5")
