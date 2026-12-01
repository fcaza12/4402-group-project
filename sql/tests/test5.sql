-- Calculate mean doctor salary by department.
SELECT i.dept_name, ROUND(AVG(d.doctor_salary),2) AS average_salary 
FROM doctors AS d JOIN in_dept AS i ON d.doctor_id = i.doctor_id 
GROUP BY i.dept_name 
ORDER BY average_salary DESC, i.dept_name;
