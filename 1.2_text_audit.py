# Name: Ravi Sharma
# Roll Number: RU-25-11147
# Unit: Unit 1
# Question Number: 1.2

text = input("Enter paragraph: ").strip() or "Madam saw civic radar. Contact sam@mail.com or 9876543210!"
pwd = input("Enter password: ") or "Pass@12345"

raw_words = text.split()
words = [w.strip(".,!?;:\"'()") for w in raw_words if w.strip(".,!?;:\"'()")]
sentences = [s.strip() for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]

upper = sum(1 for c in text if c.isupper())
lower = sum(1 for c in text if c.islower())
digits = sum(1 for c in text if c.isdigit())
spaces = sum(1 for c in text if c.isspace())
symbols = sum(1 for c in text if not c.isalnum() and not c.isspace())

palindromes = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
reversed_words = " ".join(w[::-1] for w in words)

masked = []
for tok in raw_words:
    if "@" in tok and "." in tok:
        user, domain = tok.split("@", 1)
        masked.append(user[0] + "***@" + domain)
    elif tok.isdigit() and len(tok) == 10:
        masked.append(tok[:2] + "******" + tok[-2:])
    else:
        masked.append(tok)

print("Words:", len(words), "| Sentences:", len(sentences))
print("Upper:", upper, "| Lower:", lower, "| Digits:", digits, "| Symbols:", symbols, "| Spaces:", spaces)
print("Palindromes:", palindromes)
print("Reversed words:", reversed_words)
print("Masked preview:", " ".join(masked))

checks = [
    len(pwd) >= 10,
    any(c.islower() for c in pwd) and any(c.isupper() for c in pwd),
    any(c.isdigit() for c in pwd),
    any(not c.isalnum() and not c.isspace() for c in pwd),
    not any(c.isspace() for c in pwd),
]
print("Password strength:", sum(checks), "/ 5")
