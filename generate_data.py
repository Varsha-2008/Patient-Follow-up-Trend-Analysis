"""Generate a synthetic (fake) patient follow-up dataset.
No real patient data is used. Run: python src/generate_data.py
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N_PATIENTS = 600

departments = ["Cardiology", "Diabetes Care", "Orthopedics", "Pulmonology", "General Medicine"]
dept_p = [0.22, 0.28, 0.15, 0.15, 0.20]
visit_types = ["Scheduled", "Walk-in", "Teleconsult"]

patients = pd.DataFrame({
    "patient_id": [f"P{1000+i}" for i in range(N_PATIENTS)],
    "age": rng.integers(18, 90, N_PATIENTS),
    "gender": rng.choice(["Male", "Female"], N_PATIENTS),
    "department": rng.choice(departments, N_PATIENTS, p=dept_p),
    "first_visit": pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 270, N_PATIENTS), unit="D"),
})

rows = []
for _, p in patients.iterrows():
    n_visits = rng.integers(1, 7)
    date = p.first_visit
    for v in range(n_visits):
        gap = int(rng.choice([14, 30, 45, 60, 90]))
        if v > 0:
            date = date + pd.Timedelta(days=gap + int(rng.integers(-5, 20)))
        status = rng.choice(["Attended", "Missed", "Rescheduled"], p=[0.72, 0.17, 0.11])
        rows.append({
            "patient_id": p.patient_id, "age": p.age, "gender": p.gender,
            "department": p.department, "visit_number": v + 1,
            "visit_date": date, "visit_type": rng.choice(visit_types, p=[0.6, 0.15, 0.25]),
            "followup_status": status,
            "days_since_last_visit": 0 if v == 0 else gap,
            "wait_time_min": int(max(5, rng.normal(32, 14))),
            "satisfaction_score": int(np.clip(rng.normal(3.9, 0.9), 1, 5)),
            "readmitted_30d": int(rng.random() < (0.09 + (0.04 if p.age > 65 else 0))),
        })

df = pd.DataFrame(rows)

# Inject realistic data-quality issues for the cleaning step
df.loc[df.sample(frac=0.03, random_state=1).index, "wait_time_min"] = np.nan
df.loc[df.sample(frac=0.02, random_state=2).index, "satisfaction_score"] = np.nan
df.loc[df.sample(frac=0.01, random_state=3).index, "department"] = df["department"].str.lower()
df = pd.concat([df, df.sample(15, random_state=4)])  # duplicates
df.to_csv("data/raw/patient_followups.csv", index=False)
print("Saved", df.shape, "-> data/raw/patient_followups.csv")
