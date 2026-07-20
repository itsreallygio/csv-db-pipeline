SELECT
    year_of_study,
    ROUND(AVG(post_semester_gpa)::numeric, 2) AS average_gpa
FROM ai_student_impact_data_table
GROUP BY year_of_study
ORDER BY year_of_study;