-- Verify doctor department assignments.
SELECT d.doctor_id, d.doctor_name, i.dept_name 
FROM doctors AS d 
JOIN in_dept AS i ON d.doctor_id = i.doctor_id 
ORDER BY d.doctor_id;
