# Name: Aman kumar
# Roll Number: 11751
# Unit: 5
# Question Number: 5.2

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

folder = Path(__file__).parent
subjects = ["English", "Maths", "Science", "Hindi", "Computing"]
rng = np.random.default_rng(11752)
baseline = np.linspace(30, 94, 25)[:, None]
marks = (baseline + rng.integers(-10, 11, (25, 5))).clip(0, 100).astype(int)
data = pd.DataFrame(marks, columns=subjects, index=range(1, 26))
data.index.name = "Student_ID"
averages = data.mean()
data["Total"] = data.sum(axis=1)
data["Percentage"] = data["Total"] / 5
data["Grade"] = pd.cut(data["Percentage"], [0, 40, 50, 60, 75, 101],
                       labels=list("FDCBA"), right=False)
data.to_csv(folder / "students.csv")
print(averages, data, sep="\\n")

colors = ["#15616D", "#2878AF", "#7256A5", "#DF8235", "#BA415C"]
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "axes.titleweight": "bold", "axes.titlepad": 16})


def save(fig, filename):
    fig.tight_layout()
    fig.savefig(folder / filename, dpi=300, bbox_inches="tight")
    plt.close(fig)


fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, averages, color=colors, label="Class average")
ax.bar_label(bars, fmt="%.1f", padding=4)
ax.set(title="Average marks by subject", ylabel="Marks out of 100", ylim=(0, 100))
ax.set_axisbelow(True)
ax.grid(axis="y", alpha=0.25)
ax.legend()
save(fig, "averages.png")

counts = data["Grade"].value_counts().reindex(list("ABCDF"))
fig, ax = plt.subplots(figsize=(7, 5))
wedges, _, _ = ax.pie(counts, explode=np.where(counts == counts.max(), 0.08, 0),
                      autopct="%.0f%%", startangle=90, colors=colors,
                      textprops={"color": "white", "weight": "bold"})
ax.legend(wedges, counts.index, title="Grade", loc="center left", bbox_to_anchor=(1, 0.5))
ax.set_title("Grade distribution | 25 students")
save(fig, "grades.png")

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(data["Percentage"], bins=range(0, 101, 10), color=colors[0],
        edgecolor="white", label="Students")
ax.set(title="Distribution of overall scores", xlabel="Overall percentage",
       ylabel="Number of students", xticks=range(0, 101, 10))
ax.set_axisbelow(True)
ax.grid(axis="y", alpha=0.25)
ax.legend()
save(fig, "percentages.png")
