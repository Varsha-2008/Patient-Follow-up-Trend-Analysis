-- Equivalent SQL for the main analysis (table: patient_followups)

-- 1. Overall attendance rate
SELECT ROUND(100.0 * SUM(CASE WHEN followup_status = 'Attended' THEN 1 ELSE 0 END) / COUNT(*), 1) AS attendance_pct
FROM patient_followups;

-- 2. Missed follow-up rate by department
SELECT department,
       COUNT(*) AS visits,
       SUM(CASE WHEN followup_status = 'Missed' THEN 1 ELSE 0 END) AS missed,
       ROUND(100.0 * SUM(CASE WHEN followup_status = 'Missed' THEN 1 ELSE 0 END) / COUNT(*), 1) AS missed_pct
FROM patient_followups
GROUP BY department
ORDER BY missed_pct DESC;

-- 3. Monthly attendance trend
SELECT strftime('%Y-%m', visit_date) AS month,
       COUNT(*) AS visits,
       ROUND(100.0 * SUM(CASE WHEN followup_status = 'Attended' THEN 1 ELSE 0 END) / COUNT(*), 1) AS attendance_pct
FROM patient_followups
GROUP BY month
ORDER BY month;

-- 4. High-risk patients (2+ missed visits)
SELECT patient_id, COUNT(*) AS visits,
       SUM(CASE WHEN followup_status = 'Missed' THEN 1 ELSE 0 END) AS missed
FROM patient_followups
GROUP BY patient_id
HAVING missed >= 2
ORDER BY missed DESC;

-- 5. Average wait time by satisfaction score
SELECT satisfaction_score, ROUND(AVG(wait_time_min), 1) AS avg_wait
FROM patient_followups
GROUP BY satisfaction_score
ORDER BY satisfaction_score;
