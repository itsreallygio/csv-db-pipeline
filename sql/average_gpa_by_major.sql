SELECT
    major_category,
    ROUND(AVG(post_semester_gpa)::numeric, 2) AS average_gpa
FROM ai_student_impact_data_table
GROUP BY major_category
ORDER BY average_gpa DESC;