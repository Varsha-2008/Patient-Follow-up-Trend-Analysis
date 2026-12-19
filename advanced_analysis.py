"""Deeper analysis: visit-type effect, department x visit-type heatmap,
and a high-risk patient list. Run: python src/advanced_analysis.py"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from config import CLEAN_PATH, CHART_DIR, TABLE_DIR, HIGH_RISK_MISSED_VISITS
from utils import load_clean

df = load_clean(CLEAN_PATH)

# 1. Attendance by visit type
vt = df.groupby("visit_type")["attended"].mean().mul(100).round(1)
vt.to_csv(f"{TABLE_DIR}/visit_type_attendance.csv", header=["attendance_%"])
plt.figure(figsize=(7, 4.5)); vt.plot.bar(color="#1f6feb", rot=0)
plt.title("Attendance Rate by Visit Type (%)"); plt.tight_layout()
plt.savefig(f"{CHART_DIR}/07_attendance_by_visit_type.png", dpi=150); plt.close()

# 2. Heatmap: missed rate, department x visit type
hm = df.pivot_table(index="department", columns="visit_type", values="missed", aggfunc="mean").mul(100).round(1)
hm.to_csv(f"{TABLE_DIR}/missed_heatmap_dept_visit_type.csv")
fig, ax = plt.subplots(figsize=(7, 4.5))
im = ax.imshow(hm.values, cmap="Reds")
ax.set_xticks(range(len(hm.columns)), hm.columns); ax.set_yticks(range(len(hm.index)), hm.index)
for i in range(hm.shape[0]):
    for j in range(hm.shape[1]):
        ax.text(j, i, hm.values[i, j], ha="center", va="center")
ax.set_title("Missed Rate (%) - Department x Visit Type"); fig.colorbar(im)
plt.tight_layout(); plt.savefig(f"{CHART_DIR}/08_missed_heatmap.png", dpi=150); plt.close()

# 3. High-risk patients (frequent missers)
p = df.groupby("patient_id").agg(visits=("missed", "size"), missed=("missed", "sum"),
                                 age=("age", "first"), department=("department", "first"))
risk = p[p.missed >= HIGH_RISK_MISSED_VISITS].sort_values("missed", ascending=False)
risk.to_csv(f"{TABLE_DIR}/high_risk_patients.csv")
print(f"High-risk patients (>= {HIGH_RISK_MISSED_VISITS} missed): {len(risk)} of {len(p)}")
