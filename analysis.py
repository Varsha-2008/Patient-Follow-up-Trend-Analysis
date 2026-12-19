"""Follow-up trend analysis. Run: python src/analysis.py"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/patient_followups_clean.csv", parse_dates=["visit_date"])
C, A = "#1f6feb", "#e5534b"

def save(name):
    plt.tight_layout()
    plt.savefig(f"outputs/charts/{name}.png", dpi=150)
    plt.close()

# 1. Monthly follow-up attendance trend
m = df.groupby("month").agg(visits=("attended", "size"), attended=("attended", "sum"), missed=("missed", "sum"))
m["attendance_rate_%"] = (m.attended / m.visits * 100).round(1)
m.to_csv("outputs/tables/monthly_trend.csv")
plt.figure(figsize=(9, 4.5))
plt.plot(m.index, m["attendance_rate_%"], marker="o", color=C)
plt.title("Monthly Follow-up Attendance Rate (%)"); plt.xticks(rotation=45); plt.ylabel("%")
plt.grid(alpha=.3); save("01_monthly_attendance_trend")

# 2. Missed follow-ups by department
d = df.groupby("department").agg(visits=("missed", "size"), missed=("missed", "sum"))
d["missed_rate_%"] = (d.missed / d.visits * 100).round(1)
d.sort_values("missed_rate_%", ascending=False).to_csv("outputs/tables/department_missed_rate.csv")
plt.figure(figsize=(8, 4.5))
d["missed_rate_%"].sort_values().plot.barh(color=A)
plt.title("Missed Follow-up Rate by Department (%)"); save("02_missed_by_department")

# 3. Attendance by age group
a = df.groupby("age_group", observed=True)["attended"].mean().mul(100).round(1)
a.to_csv("outputs/tables/age_group_attendance.csv")
plt.figure(figsize=(7, 4.5)); a.plot.bar(color=C, rot=0)
plt.title("Attendance Rate by Age Group (%)"); save("03_attendance_by_age")

# 4. Wait time vs satisfaction
w = df.groupby("satisfaction_score")["wait_time_min"].mean().round(1)
plt.figure(figsize=(7, 4.5)); w.plot.bar(color="#2da44e", rot=0)
plt.title("Average Wait Time (min) by Satisfaction Score"); save("04_wait_vs_satisfaction")

# 5. Follow-up gap distribution
plt.figure(figsize=(7, 4.5))
df[df.days_since_last_visit > 0]["days_since_last_visit"].plot.hist(bins=15, color=C)
plt.title("Days Between Follow-up Visits"); plt.xlabel("Days"); save("05_followup_gap")

# 6. 30-day readmission by age group
r = df.groupby("age_group", observed=True)["readmitted_30d"].mean().mul(100).round(1)
plt.figure(figsize=(7, 4.5)); r.plot.bar(color=A, rot=0)
plt.title("30-Day Readmission Rate by Age Group (%)"); save("06_readmission_by_age")

# Key insights summary
summary = {
    "total_visits": len(df), "unique_patients": df.patient_id.nunique(),
    "overall_attendance_%": round(df.attended.mean() * 100, 1),
    "overall_missed_%": round(df.missed.mean() * 100, 1),
    "avg_wait_min": round(df.wait_time_min.mean(), 1),
    "avg_satisfaction": round(df.satisfaction_score.mean(), 2),
    "readmission_%": round(df.readmitted_30d.mean() * 100, 1),
    "worst_dept_missed": d["missed_rate_%"].idxmax(),
}
pd.Series(summary).to_csv("outputs/tables/key_metrics.csv", header=["value"])
for k, v in summary.items():
    print(f"{k}: {v}")
