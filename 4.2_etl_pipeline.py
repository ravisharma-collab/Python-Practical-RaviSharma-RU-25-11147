# Name: Ravi SHarma
# Roll Number: RU-25-11147
# Unit: Unit 4
# Question Number: 4.2

import csv
import json
from pathlib import Path
import xml.etree.ElementTree as ET

base = Path(__file__).parent
csv_path = base / "records.csv"

rows = [
    ["ID", "Name", "Category", "Score", "Status"],
    ["1", "Aarav", "A", "90", "Pass"], ["2", "Bhavna", "A", "70", "Pass"],
    ["3", "Chetan", "B", "85", "Pass"], ["4", "Divya", "B", "60", "Fail"],
    ["5", "Esha", "A", "78", "Pass"], ["6", "Farhan", "B", "92", "Pass"],
    ["7", "Geeta", "A", "65", "Fail"], ["8", "Harsh", "B", "80", "Pass"],
    ["9", "Ira", "A", "88", "Pass"], ["10", "Jay", "B", "76", "Pass"],
]
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)

with open(csv_path, "r", encoding="utf-8") as f:
    data = [
        {"id": r["ID"], "name": r["Name"], "category": r["Category"], "score": float(r["Score"]), "status": r["Status"]}
        for r in csv.DictReader(f)
    ]

summary = {}
for cat in sorted({d["category"] for d in data}):
    vals = [d["score"] for d in data if d["category"] == cat]
    summary[cat] = {"count": len(vals), "mean": round(sum(vals) / len(vals), 2), "min": min(vals), "max": max(vals)}

filtered = [d for d in data if d["score"] >= 75]

with open(base / "output.json", "w", encoding="utf-8") as f:
    json.dump({"summary": summary, "records": filtered}, f, indent=2)

root_xml = ET.Element("Records")
for d in filtered:
    el = ET.SubElement(root_xml, "Record", id=d["id"])
    for k, v in d.items():
        ET.SubElement(el, k).text = str(v)
ET.ElementTree(root_xml).write(base / "output.xml", encoding="utf-8", xml_declaration=True)

tr = "".join(f"<tr><td>{d['id']}</td><td>{d['name']}</td><td>{d['category']}</td><td>{d['score']}</td><td>{d['status']}</td></tr>" for d in filtered)
html = f"<table border='1'><tr><th>ID</th><th>Name</th><th>Category</th><th>Score</th><th>Status</th></tr>{tr}</table>"
with open(base / "output.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Summary:", summary, "| Filtered:", len(filtered))
