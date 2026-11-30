CREATE TABLE IF NOT EXISTS patients (
    patient_id INTEGER PRIMARY KEY,
    patient_name TEXT NOT NULL,
    patient_email TEXT NOT NULL UNIQUE,
    patient_dob TEXT CHECK (patient_dob IS date(patient_dob)), -- that check is to enforce YYYY-MM-DD format
    patient_is_male INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS doctors (
    doctor_id INTEGER PRIMARY KEY,
    doctor_name TEXT NOT NULL,
    doctor_email TEXT NOT NULL UNIQUE,
    doctor_dob TEXT CHECK (doctor_dob IS date(doctor_dob)),
    doctor_is_male INTEGER NOT NULL,
    doctor_salary INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS depts (
    dept_name TEXT PRIMARY KEY NOT NULL,
    dept_building_wing TEXT NOT NULL,
    dept_budget INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS treats (
    doctor_id INTEGER NOT NULL REFERENCES doctors(doctor_id) ON DELETE CASCADE, -- on delete: if a doctor is deleted, delete this row too
    patient_id INTEGER NOT NULL REFERENCES patients(patient_id) ON DELETE CASCADE, -- on delete: if a patient is deleted, delete this row too
    PRIMARY KEY (doctor_id, patient_id)
);

CREATE TABLE IF NOT EXISTS in_dept (
    doctor_id INTEGER PRIMARY KEY REFERENCES doctors(doctor_id) ON DELETE CASCADE,
    dept_name TEXT NOT NULL REFERENCES depts(dept_name) ON DELETE RESTRICT ON UPDATE CASCADE -- on delete: can't delete a department with doctors in it. on update: if a dept name changes, chagne it here too.
);