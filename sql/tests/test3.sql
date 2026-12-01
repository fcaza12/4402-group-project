-- Remove untreated patients from the database
DELETE FROM patients as p
WHERE NOT EXISTS (
    SELECT *
    FROM treats as t
    WHERE t.patient_id = p.patient_id
)