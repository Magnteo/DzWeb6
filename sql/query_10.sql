SELECT DISTINCT s.name_subjects
FROM subjects s
JOIN grades g ON s.id = g.subjects_id
WHERE g.students_id =1 AND s.teacher_id =1