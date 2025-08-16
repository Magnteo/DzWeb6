SELECT s.id , s.name ,AVG(g.grades) AS avg_grade
FROM students s 
JOIN grades g ON s.id = g.students_id
GROUP BY s.id
ORDER BY avg_grade DESC
LIMIT 5;
