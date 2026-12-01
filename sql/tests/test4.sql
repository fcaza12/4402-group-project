-- Attempt to treat a non-existent patient
INSERT INTO treats(patient_id, doctor_id)
VALUES (100000, 1)