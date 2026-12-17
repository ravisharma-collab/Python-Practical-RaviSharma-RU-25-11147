# Name: Ravi SHarma
# Roll Number: RU-25-11147
# Unit: Unit 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
from pathlib import Path

base = Path(__file__).parent
log_path = base / "server.log"

sample = [
    f"2026-12-17 11:{i:02d}:00 {['INFO', 'WARNING', 'ERROR'][i % 3 if i % 4 else 0]} Worker message {i}"
    for i in range(20)
]
with open(log_path, "w", encoding="utf-8") as f:
    for line in sample:
        f.write(line + "\n")

with open(log_path, "r", encoding="utf-8") as f:
    content = f.read()

lines = content.splitlines()
words = content.split()
chars = len(content)

counts = {
    "INFO": sum(1 for l in lines if " INFO " in l),
    "WARNING": sum(1 for l in lines if " WARNING " in l),
    "ERROR": sum(1 for l in lines if " ERROR " in l),
}
top5 = Counter(w.strip(".,").lower() for w in words if w.strip(".,").isalpha()).most_common(5)

report = (
    f"Lines: {len(lines)}
"
    f"Words: {len(words)}
"
    f"Characters: {chars}
"
    f"Severities: {counts}
"
    f"Top 5 words: {top5}
"
)
with open(base / "report.txt", "w", encoding="utf-8") as f:
    f.write(report)

with open(base / "audit.txt", "a", encoding="utf-8") as f:
    f.write(f"Executed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
")

print(report)
