SELECT doctor_name
FROM doctors as d
WHERE EXISTS (
    SELECT *
    FROM in_dept as i
    WHERE i.doctor_id = d.doctor_id AND i.dept_name = "cardiology"
)