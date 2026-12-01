-- Verify the many-to-many treatment relationship.
SELECT p.patient_name, d.doctor_name 
FROM patients AS p 
JOIN treats AS t ON p.patient_id=t.patient_id 
JOIN doctors AS d ON t.doctor_id=d.doctor_id 
ORDER BY p.patient_name, d.doctor_name;
