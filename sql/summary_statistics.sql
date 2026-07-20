SELECT
    COUNT(*) AS total_students,

    AVG(pre_semester_gpa) AS avg_pre_gpa,
    AVG(post_semester_gpa) AS avg_post_gpa,

    AVG(weekly_genai_hours) AS avg_genai_hours,
    AVG(traditional_study_hours) AS avg_study_hours,

    AVG(skill_retention_score) AS avg_skill_retention,

    MIN(post_semester_gpa) AS lowest_gpa,
    MAX(post_semester_gpa) AS highest_gpa

FROM ai_student_impact_data_table;