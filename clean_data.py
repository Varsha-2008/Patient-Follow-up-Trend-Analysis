"""Clean the raw follow-up data. Run: python src/clean_data.py"""
import pandas as pd

df = pd.read_csv("data/raw/patient_followups.csv", parse_dates=["visit_date"])
print("Raw shape:", df.shape)

df = df.drop_duplicates()
df["department"] = df["department"].str.strip().str.title()
df["gender"] = df["gender"].str.strip().str.title()

# Fill missing numeric values with the department median
for col in ["wait_time_min", "satisfaction_score"]:
    df[col] = df.groupby("department")[col].transform(lambda s: s.fillna(s.median()))
df["satisfaction_score"] = df["satisfaction_score"].round().astype(int)

df["age_group"] = pd.cut(df["age"], [17, 35, 50, 65, 120],
                         labels=["18-35", "36-50", "51-65", "65+"])
df["month"] = df["visit_date"].dt.to_period("M").astype(str)
df["attended"] = (df["followup_status"] == "Attended").astype(int)
df["missed"] = (df["followup_status"] == "Missed").astype(int)

df.to_csv("data/processed/patient_followups_clean.csv", index=False)
print("Clean shape:", df.shape, "| missing values:", int(df.isna().sum().sum()))
