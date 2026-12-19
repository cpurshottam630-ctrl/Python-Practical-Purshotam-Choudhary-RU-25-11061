# Name: <Your Name>
# Roll Number: <Your Roll No>
# Unit: 5 | Question: 5.2 - Multi-Chart Student Performance Report
import matplotlib
matplotlib.use("Agg")          # save files without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]


def grade(p):
    return "A" if p >= 90 else "B" if p >= 75 else "C" if p >= 60 else "D" if p >= 40 else "F"


def main():
    rng = np.random.default_rng(42)
    df = pd.DataFrame(rng.integers(30, 100, size=(24, 5)), columns=SUBJECTS)
    df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100
    df["Grade"] = df["Percentage"].apply(grade)

    averages = df[SUBJECTS].mean()
    print("Subject averages:\n", averages.round(2))
    print("\nGrade counts:\n", df["Grade"].value_counts())
    print(df.head())

    # (a) Bar chart
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(SUBJECTS, averages, color=["#e74c3c", "#3498db", "#2ecc71", "#f1c40f", "#9b59b6"],
                  label="Average marks")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average marks", ylim=(0, 100))
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig("bar_chart.png", dpi=300)
    plt.close(fig)

    # (b) Pie chart
    counts = df["Grade"].value_counts()
    explode = [0.12] + [0] * (len(counts) - 1)         # explode top slice
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode,
           shadow=True, startangle=90)
    ax.set_title("Grade Distribution")
    ax.legend(counts.index, title="Grade", loc="upper right")
    fig.tight_layout()
    fig.savefig("pie_chart.png", dpi=300)
    plt.close(fig)

    # (c) Histogram
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, color="#16a085", edgecolor="black", label="Students")
    ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of students")
    ax.grid(linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig("histogram.png", dpi=300)
    plt.close(fig)

    print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")


if __name__ == "__main__":
    main()
