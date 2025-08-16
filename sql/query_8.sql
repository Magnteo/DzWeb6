SELECT AVG(g.grades) AS avg_grade
FROM grades g
JOIN subjects s ON g.subjects_id =s.id
WHERE s.teacher_id = 1;