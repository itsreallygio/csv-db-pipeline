SELECT
    COUNT(*) - COUNT(student_id) AS missing_student_id,
    COUNT(*) - COUNT(major_category) AS missing_major_category,
    COUNT(*) - COUNT(year_of_study) AS missing_year_of_study,
    COUNT(*) - COUNT(pre_semester_gpa) AS missing_pre_semester_gpa,
    COUNT(*) - COUNT(weekly_genai_hours) AS missing_weekly_genai_hours,
    COUNT(*) - COUNT(post_semester_gpa) AS missing_post_semester_gpa,
    COUNT(*) - COUNT(skill_retention_score) AS missing_skill_retention_score,
    COUNT(*) - COUNT(burnout_risk_level) AS missing_burnout_risk_level
FROM ai_student_impact_data_table;