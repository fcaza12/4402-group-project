-- Count doctors per department, including empty departments.
SELECT dp.dept_name, COUNT(i.doctor_id) AS total_doctors 
FROM depts AS dp LEFT JOIN in_dept AS i ON dp.dept_name = i.dept_name 
GROUP BY dp.dept_name 
ORDER BY dp.dept_name;
