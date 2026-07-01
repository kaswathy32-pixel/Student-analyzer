import pandas as pd
import matplotlib.pyplot as plt

# ── 1. Create sample data ──────────────────────────────────────────────────
data = {
    "Name":    ["Arun", "Meena", "Rahul", "Priya", "Kiran",
                "Divya", "Sanjay", "Lakshmi", "Arjun", "Nisha"],
    "Maths":   [88, 72, 95, 60, 78, 85, 50, 91, 66, 74],
    "Science": [76, 85, 90, 55, 80, 70, 62, 88, 72, 68],
    "English": [82, 90, 78, 70, 65, 88, 55, 76, 80, 92],
    "History": [70, 68, 85, 75, 60, 78, 58, 82, 74, 80],
}

# ── 2. Build DataFrame ─────────────────────────────────────────────────────
df = pd.DataFrame(data)

# ── 3. Compute new columns ─────────────────────────────────────────────────
df["Total"]   = df[["Maths", "Science", "English", "History"]].sum(axis=1)
df["Average"] = df["Total"] / 4

def assign_grade(avg: float) -> str:
    if   avg >= 85: return "A"
    elif avg >= 70: return "B"
    elif avg >= 55: return "C"
    else:           return "D"

df["Grade"] = df["Average"].apply(assign_grade)

# ── 4. Console report ──────────────────────────────────────────────────────
print("=" * 55)
print("        STUDENT MARKS REPORT")
print("=" * 55)
print(df[["Name", "Total", "Average", "Grade"]].to_string(index=False))
print()
print("── Class Statistics ──────────────────────────────────")
print(f"  Highest average : {df['Average'].max():.1f}  ({df.loc[df['Average'].idxmax(), 'Name']})")
print(f"  Lowest  average : {df['Average'].min():.1f}  ({df.loc[df['Average'].idxmin(), 'Name']})")
print(f"  Class   average : {df['Average'].mean():.1f}")
print()
print("── Grade Distribution ────────────────────────────────")
print(df["Grade"].value_counts().to_string())
print("=" * 55)

# ── 5. Plots ───────────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(12, 9))
fig.suptitle("Student Marks Analyzer", fontsize=15, fontweight="bold")

colors = ["#5b8dee", "#f4a942", "#48bb78", "#e05c5c"]

# Chart 1 – Bar chart: average score per student
axes[0, 0].bar(df["Name"], df["Average"], color=colors[0], edgecolor="white")
axes[0, 0].axhline(df["Average"].mean(), color="red", linestyle="--", linewidth=1, label="Class avg")
axes[0, 0].set_title("Average Score per Student")
axes[0, 0].set_ylabel("Average (%)")
axes[0, 0].tick_params(axis="x", rotation=45)
axes[0, 0].legend()

# Chart 2 – Pie chart: grade distribution
grade_counts = df["Grade"].value_counts()
axes[0, 1].pie(grade_counts, labels=grade_counts.index, autopct="%1.0f%%",
               colors=["#48bb78", "#5b8dee", "#f4a942", "#e05c5c"])
axes[0, 1].set_title("Grade Distribution")

# Chart 3 – Line chart: subject averages
subjects     = ["Maths", "Science", "English", "History"]
subject_avgs = [df[s].mean() for s in subjects]
axes[1, 0].plot(subjects, subject_avgs, marker="o", color=colors[1], linewidth=2)
axes[1, 0].fill_between(subjects, subject_avgs, alpha=0.15, color=colors[1])
axes[1, 0].set_title("Subject-wise Class Average")
axes[1, 0].set_ylabel("Average (%)")
axes[1, 0].set_ylim(50, 100)

# Chart 4 – Horizontal bar: top 5 students by total
top5 = df.nlargest(5, "Total")[["Name", "Total"]].sort_values("Total")
axes[1, 1].barh(top5["Name"], top5["Total"], color=colors[2], edgecolor="white")
axes[1, 1].set_title("Top 5 Students by Total Score")
axes[1, 1].set_xlabel("Total Score")

plt.tight_layout()
plt.savefig("student_marks_charts.png", dpi=130, bbox_inches="tight")
plt.show()
print("Charts saved to student_marks_charts.png")