SELECT
    major_category,
    ROUND(AVG(weekly_genai_hours)::numeric, 2) AS avg_genai_hours
FROM ai_student_impact_data_table
GROUP BY major_category
ORDER BY avg_genai_hours DESC;