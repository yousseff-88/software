-- 1. Only existing marks below 70. Each INNER JOIN requires a matching row.
SELECT s.name, c.code, g.score
FROM grades g INNER JOIN enrollments e ON g.enrollment_id=e.id
INNER JOIN students s ON s.id=e.student_id
INNER JOIN courses c ON c.id=e.course_id
WHERE g.score < 70 ORDER BY g.score, s.name;

-- 2. LEFT JOIN keeps a course even when nobody has enrolled.
SELECT c.code, COUNT(e.id) AS enrolled, COUNT(g.score) AS marked,
       COALESCE(SUM(g.score),0) AS points, ROUND(AVG(g.score),1) AS mean
FROM courses c LEFT JOIN enrollments e ON c.id=e.course_id
LEFT JOIN grades g ON e.id=g.enrollment_id
GROUP BY c.id, c.code ORDER BY c.id;

-- 3. RIGHT JOIN keeps all students, including those waiting to enroll.
SELECT s.name, COUNT(e.id) AS courses
FROM enrollments e RIGHT JOIN students s ON e.student_id=s.id
GROUP BY s.id,s.name ORDER BY s.name;

-- 4. WHERE filters events first. HAVING filters groups after counting.
SELECT c.code, COUNT(*) AS completions
FROM activity a INNER JOIN enrollments e ON a.enrollment_id=e.id
INNER JOIN courses c ON e.course_id=c.id
WHERE a.event='Completed lesson'
GROUP BY c.id,c.code HAVING COUNT(*)>=2 ORDER BY c.code;
