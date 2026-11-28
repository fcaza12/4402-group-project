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
    dept_name TEXT PRIMARY KEY,
    dept_building_wing TEXT NOT NULL,
    dept_budget INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS treats (
    doctor_id INTEGER,
    patient_id INTEGER
);

CREATE TABLE IF NOT EXISTS in_dept (
    doctor_id INTEGER PRIMARY KEY,
    dept_name TEXT NOT NULL
);