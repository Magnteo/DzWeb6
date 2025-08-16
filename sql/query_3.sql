SELECT st.group_id , AVG(g.grades) AS avg_grade
FROM students st
JOIN grades g ON st.id = g.students_id
WHERE g.subjects_id =1
GROUP BY st.group_id;