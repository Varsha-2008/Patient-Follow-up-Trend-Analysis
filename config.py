"""Central place for file paths and settings."""
RAW_PATH = "data/raw/patient_followups.csv"
CLEAN_PATH = "data/processed/patient_followups_clean.csv"
CHART_DIR = "outputs/charts"
TABLE_DIR = "outputs/tables"
AGE_BINS = [17, 35, 50, 65, 120]
AGE_LABELS = ["18-35", "36-50", "51-65", "65+"]
HIGH_RISK_MISSED_VISITS = 2   # patients with this many missed visits or more are flagged
