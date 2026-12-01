-- Identify patients treated by multiple doctors.
SELECT p.patient_id, p.patient_name, COUNT(t.doctor_id) AS total_doctors 
FROM patients AS p JOIN treats AS t ON p.patient_id=t.patient_id 
GROUP BY p.patient_id,p.patient_name 
HAVING COUNT(t.doctor_id)>1 
ORDER BY p.patient_id;
