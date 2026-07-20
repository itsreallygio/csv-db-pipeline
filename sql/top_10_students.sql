SELECT
    student_id,
    major_category,
    post_semester_gpa
FROM ai_student_impact_data_table
ORDER BY post_semester_gpa DESC
LIMIT 10;