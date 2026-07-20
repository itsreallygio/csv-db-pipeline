SELECT
    perceived_ai_dependency,
    ROUND(AVG(post_semester_gpa)::numeric, 2) AS average_gpa
FROM ai_student_impact_data_table
GROUP BY perceived_ai_dependency
ORDER BY perceived_ai_dependency;