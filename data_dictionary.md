# Data Dictionary

| Column | Type | Description |
|---|---|---|
| patient_id | text | Unique patient ID (e.g. P1000) |
| age | integer | Patient age in years |
| gender | text | Male / Female |
| department | text | Cardiology, Diabetes Care, Orthopedics, Pulmonology, General Medicine |
| visit_number | integer | 1 = first visit, 2+ = follow-ups |
| visit_date | date | Date of the visit |
| visit_type | text | Scheduled, Walk-in, Teleconsult |
| followup_status | text | Attended, Missed, Rescheduled |
| days_since_last_visit | integer | Gap from the previous visit (0 for first visit) |
| wait_time_min | number | Waiting time in minutes |
| satisfaction_score | integer | 1 (low) to 5 (high) |
| readmitted_30d | 0/1 | 1 if readmitted within 30 days |
| age_group | text | 18-35, 36-50, 51-65, 65+ (added in cleaning) |
| month | text | YYYY-MM of the visit (added in cleaning) |
| attended | 0/1 | 1 if status is Attended (added in cleaning) |
| missed | 0/1 | 1 if status is Missed (added in cleaning) |
