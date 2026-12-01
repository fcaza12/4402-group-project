-- Select patients getting treated by doctors in the emergency department
WITH emergency_doctors AS (
    SELECT doctor_id
    FROM doctors as d
    WHERE EXISTS (
        SELECT *
        FROM in_dept as i
        WHERE i.doctor_id = d.doctor_id AND i.dept_name = "emergency"
)
)

SELECT patient_id, patient_name
FROM patients as p
WHERE EXISTS (
    SELECT *
    FROM treats as t
    WHERE t.patient_id == p.patient_id AND t.doctor_id IN emergency_doctors
)