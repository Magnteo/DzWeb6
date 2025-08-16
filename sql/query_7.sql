SELECT st.name AS student_name , g.grades
FROM students st
JOIN grades g ON st.id = g.students_id
WHERE st.group_id =1 AND g.subjects_id =1;
