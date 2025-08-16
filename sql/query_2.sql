SELECT s.id , s.name ,AVG(g.grades) AS avg_grade
FROM students s 
JOIN grades g on s.id = g.students_id
WHERE g.subjects_id = 1
GROUP BY s.id
ORDER BY avg_grade DESC
LIMIT 1;
