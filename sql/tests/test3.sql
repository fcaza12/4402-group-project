-- Remove doctors from the neurology department
DELETE FROM doctors as d
WHERE EXISTS (
    SELECT *
    FROM in_dept as i
    WHERE i.doctor_id = d.doctor_id AND i.dept_name = "neurology"
)