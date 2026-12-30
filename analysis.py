import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

df = pd.read_csv("students.csv")
subjects = ["math", "english", "science"]
df["average_score"] = df[subjects].mean(axis=1)
df["performance"] = df["average_score"].apply(lambda x: "Pass" if x >= 60 else "Needs Support")

print("DATA OVERVIEW")
print(df.head())
print("\nAverage score:", round(df["average_score"].mean(), 2))
print("\nAverage by subject:\n", df[subjects].mean().round(2))
print("\nTop students:\n", df.nlargest(5, "average_score")[["name", "average_score"]])
print("\nPerformance counts:\n", df["performance"].value_counts())
print("\nAverage score by city:\n", df.groupby("city")["average_score"].mean().round(2))

Path("outputs").mkdir(exist_ok=True)
sns.set_theme(style="whitegrid")
plt.figure(figsize=(8, 5))
sns.barplot(data=df.melt(id_vars="name", value_vars=subjects), x="variable", y="value")
plt.title("Average Score by Subject")
plt.xlabel("Subject"); plt.ylabel("Average score")
plt.tight_layout(); plt.savefig("outputs/subject_averages.png"); plt.close()

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="attendance", y="average_score", hue="performance", s=90)
plt.title("Attendance vs Average Score")
plt.tight_layout(); plt.savefig("outputs/attendance_vs_score.png"); plt.close()
print("\nCharts saved in outputs/")
