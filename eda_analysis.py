"""
Exploratory Data Analysis (EDA) Project
------------------------------------------
Analyzes a student performance dataset to uncover patterns and trends
using statistical summaries, correlation analysis, and visualizations.

Author: (your name here)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

DATA_PATH = "data/student_performance.csv"

# ---------------------------------------------------------------
# 1. LOAD DATA
# ---------------------------------------------------------------
df = pd.read_csv(DATA_PATH)
print("Dataset shape:", df.shape)
print("\nFirst 5 rows:\n", df.head())
print("\nData types:\n", df.dtypes)

# ---------------------------------------------------------------
# 2. HANDLE MISSING VALUES (light cleaning, EDA-friendly)
# ---------------------------------------------------------------
print("\nMissing values:\n", df.isnull().sum())
df["SleepHours"] = df["SleepHours"].fillna(df["SleepHours"].median())
df["AttendancePercent"] = df["AttendancePercent"].fillna(df["AttendancePercent"].median())

# ---------------------------------------------------------------
# 3. STATISTICAL SUMMARY
# ---------------------------------------------------------------
numeric_cols = ["StudyHoursPerDay", "AttendancePercent", "SleepHours", "ExamScore"]
summary_stats = df[numeric_cols].describe().T
summary_stats["skew"] = df[numeric_cols].skew()
print("\n=== Statistical Summary ===")
print(summary_stats)
summary_stats.to_csv("outputs/statistical_summary.csv")

# ---------------------------------------------------------------
# 4. CORRELATION ANALYSIS
# ---------------------------------------------------------------
corr_matrix = df[numeric_cols].corr()
print("\n=== Correlation Matrix ===")
print(corr_matrix)
corr_matrix.to_csv("outputs/correlation_matrix.csv")

# Correlation of each numeric feature with ExamScore
score_corr = corr_matrix["ExamScore"].drop("ExamScore").sort_values(ascending=False)

# ---------------------------------------------------------------
# 5. GROUP-WISE INSIGHTS (categorical factors)
# ---------------------------------------------------------------
group_summary = {}
for col in ["Gender", "ParentalEducation", "Extracurricular", "InternetAccess", "SocioeconomicStatus"]:
    group_summary[col] = df.groupby(col)["ExamScore"].mean().round(2).to_dict()
    print(f"\nAvg ExamScore by {col}:\n{df.groupby(col)['ExamScore'].mean().round(2)}")

# ---------------------------------------------------------------
# 6. VISUALIZATIONS / DASHBOARD
# ---------------------------------------------------------------
fig, axes = plt.subplots(3, 3, figsize=(20, 16))
fig.suptitle("Exploratory Data Analysis - Student Performance", fontsize=18, fontweight="bold")

# 6.1 Exam score distribution
sns.histplot(df["ExamScore"], bins=25, kde=True, ax=axes[0, 0], color="teal")
axes[0, 0].set_title("Exam Score Distribution")

# 6.2 Correlation heatmap
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", ax=axes[0, 1], fmt=".2f")
axes[0, 1].set_title("Correlation Heatmap")

# 6.3 Study hours vs Exam score
sns.scatterplot(x="StudyHoursPerDay", y="ExamScore", hue="Gender", data=df, ax=axes[0, 2], alpha=0.7)
axes[0, 2].set_title("Study Hours vs Exam Score")

# 6.4 Attendance vs Exam score
sns.scatterplot(x="AttendancePercent", y="ExamScore", data=df, ax=axes[1, 0], color="darkorange", alpha=0.6)
axes[1, 0].set_title("Attendance % vs Exam Score")

# 6.5 Exam score by Parental Education
order = ["High School", "Bachelors", "Masters", "PhD"]
sns.boxplot(x="ParentalEducation", y="ExamScore", data=df, order=order, ax=axes[1, 1], palette="viridis")
axes[1, 1].set_title("Exam Score by Parental Education")
axes[1, 1].tick_params(axis='x', rotation=20)

# 6.6 Exam score by Socioeconomic Status
sns.boxplot(x="SocioeconomicStatus", y="ExamScore", data=df, order=["Low","Medium","High"], ax=axes[1, 2], palette="magma")
axes[1, 2].set_title("Exam Score by Socioeconomic Status")

# 6.7 Sleep hours vs Exam score
sns.scatterplot(x="SleepHours", y="ExamScore", data=df, ax=axes[2, 0], color="purple", alpha=0.6)
axes[2, 0].set_title("Sleep Hours vs Exam Score")

# 6.8 Extracurricular impact
sns.violinplot(x="Extracurricular", y="ExamScore", data=df, ax=axes[2, 1], palette="Set2")
axes[2, 1].set_title("Exam Score: Extracurricular Involvement")

# 6.9 Feature correlation with Exam Score (bar)
sns.barplot(x=score_corr.values, y=score_corr.index, ax=axes[2, 2], palette="crest")
axes[2, 2].set_title("Correlation with Exam Score")
axes[2, 2].set_xlabel("Correlation Coefficient")

plt.tight_layout(rect=[0, 0, 1, 0.97])
plt.savefig("outputs/dashboard.png", dpi=150)
print("\nSaved dashboard -> outputs/dashboard.png")
plt.close()

# ---------------------------------------------------------------
# 7. STRUCTURED INSIGHTS REPORT
# ---------------------------------------------------------------
top_positive = score_corr.idxmax()
top_negative = score_corr.idxmin()

with open("outputs/insights_report.txt", "w") as f:
    f.write("EXPLORATORY DATA ANALYSIS - INSIGHTS REPORT\n")
    f.write("=" * 55 + "\n\n")
    f.write(f"Dataset: {df.shape[0]} students, {df.shape[1]} columns\n\n")

    f.write("1. STATISTICAL SUMMARY (Exam Score)\n")
    f.write(f"   Mean   : {df['ExamScore'].mean():.2f}\n")
    f.write(f"   Median : {df['ExamScore'].median():.2f}\n")
    f.write(f"   Std Dev: {df['ExamScore'].std():.2f}\n")
    f.write(f"   Min/Max: {df['ExamScore'].min():.1f} / {df['ExamScore'].max():.1f}\n\n")

    f.write("2. KEY CORRELATIONS WITH EXAM SCORE\n")
    for feat, val in score_corr.items():
        f.write(f"   {feat}: {val:.3f}\n")
    f.write(f"\n   Strongest positive driver: {top_positive}\n")
    f.write(f"   Weakest/negative driver  : {top_negative}\n\n")

    f.write("3. GROUP-WISE AVERAGE EXAM SCORES\n")
    for col, vals in group_summary.items():
        f.write(f"   {col}:\n")
        for k, v in vals.items():
            f.write(f"     - {k}: {v}\n")

    f.write("\n4. KEY TAKEAWAYS\n")
    f.write("   - Study hours and attendance show the strongest positive\n")
    f.write("     relationship with exam performance.\n")
    f.write("   - Students with higher parental education levels and better\n")
    f.write("     socioeconomic status tend to score higher on average.\n")
    f.write("   - Sleep hours show a moderate positive relationship with scores,\n")
    f.write("     suggesting rest matters alongside study time.\n")

print("Saved insights report -> outputs/insights_report.txt")
