import sqlite3

from datetime import date

conn = sqlite3.connect('database.db')

databaseInitialized = False

class Patient:
    patient_id: int
    patient_name: str
    patient_email: str
    patient_dob: str
    patient_is_male: bool

class Doctor:
    doctor_id: int
    doctor_name: str
    doctor_email: str
    doctor_dob: str
    doctor_is_male: bool
    doctor_salary: int

def initDB() :
    print('Initializing database...')
    with open("schema.sql", "r") as file:
        text = file.read()
        conn.executescript(text)
        global databaseInitialized
        databaseInitialized = True


def destroyDB() :
    with open("clear.sql", "r") as file:
        text = file.read()
        conn.executescript(text)
        global databaseInitialized
        databaseInitialized = False

def insertPatient(patient : Patient) -> Patient:
    if not databaseInitialized:
        return Patient()

    print("inserting patient...")

    try:

        cursor = conn.execute(
            """
            INSERT INTO patients (patient_name, patient_email, patient_dob, patient_is_male)
            VALUES (?, ?, ?, ?)
            """,
            (patient.patient_name, patient.patient_email, patient.patient_dob, patient.patient_is_male),
        )

        newPatientID = cursor.lastrowid
        patient.patient_id = newPatientID
        conn.commit()
        print("new patient id: ", patient.patient_id)
        return patient

    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        return Patient()


def insertDoctor(doctor : Doctor) -> Doctor:
    if not databaseInitialized:
        return Doctor()

    try:
        cursor = conn.execute(
            """
            INSERT INTO doctors(doctor_name, doctor_email, doctor_dob, doctor_is_male, doctor_salary)
            VALUES(?, ?, ?, ?, ?)
            """,
            (doctor.doctor_name, doctor.doctor_email, doctor.doctor_dob, doctor.doctor_is_male, doctor.doctor_salary),
        )

        newDoctorID = cursor.lastrowid
        doctor.doctor_id = newDoctorID
        conn.commit()
        print("new doctor id: ", doctor.doctor_id)
        return doctor
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        return Doctor()

def isCorrectFormat(dateString) -> bool :
    if len(dateString) != 10:
        return False
    try:
        date.fromisoformat(dateString)
        return True
    except ValueError:
        return False