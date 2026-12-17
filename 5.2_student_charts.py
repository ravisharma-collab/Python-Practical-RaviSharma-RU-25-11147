# Name: Ravi SHarma
# Roll Number: RU-25-11147
# Unit: Unit 5
# Question Number: 5.2

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

base = Path(__file__).parent
rng = np.random.default_rng(12)
subjects = ["Math", "Science", "English", "Python", "History"]
df = pd.DataFrame(rng.integers(55, 100, (22, 5)), columns=subjects)
df["Percentage"] = df[subjects].mean(axis=1)

def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)

fig, ax = plt.subplots()
bars = ax.bar(subjects, df[subjects].mean(), color="steelblue", label="Avg Marks")
ax.bar_label(bars, fmt="%.1f")
ax.set_title("Subject Averages"); ax.legend(); ax.grid(axis="y")
plt.tight_layout(); plt.savefig(base / "bar.png", dpi=200); plt.close(fig)

gc = df["Grade"].value_counts()
gc = gc[gc > 0]
fig, ax = plt.subplots()
ax.pie(gc.values, labels=gc.index, explode=[0.1 if i == 0 else 0 for i in range(len(gc))], autopct="%1.1f%%")
ax.set_title("Grade Distribution"); ax.legend(gc.index)
plt.tight_layout(); plt.savefig(base / "pie.png", dpi=200); plt.close(fig)

fig, ax = plt.subplots()
ax.hist(df["Percentage"], bins=6, color="seagreen", edgecolor="black", label="Percentage")
ax.set_title("Percentage Histogram"); ax.legend(); ax.grid(axis="y")
plt.tight_layout(); plt.savefig(base / "hist.png", dpi=200); plt.close(fig)
print("Charts saved.")
