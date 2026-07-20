SELECT
    ROUND(AVG(post_semester_gpa - pre_semester_gpa)::numeric, 2) AS average_gpa_change
FROM ai_student_impact_data_table;