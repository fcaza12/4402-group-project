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
    doctor_dept: str

class Dept:
    dept_name: str
    dept_building_wing: str
    dept_budget: int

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

        cursor = conn.execute(
            "SELECT 1 FROM depts WHERE dept_name = ? LIMIT 1", (doctor.doctor_dept)
        )

        exists = (cursor.fetchone() is not None)

        if not exists:
            print("tried to add a doctor to dept : ", doctor.doctor_dept, "that does not exist.")
        else:
            cursor = conn.execute(
                """
                INSERT INTO in_dept(doctor_id, dept_name) 
                VALUES(?, ?)
                """,
                (doctor.doctor_id, doctor.doctor_dept),
            )

        conn.commit()
        print("new doctor id: ", doctor.doctor_id)
        return doctor
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        return Doctor()

def deletePatient(patientID : int) :
    if not databaseInitialized:
        return
    try:
        cursor = conn.execute(
            """
            DELETE FROM patients WHERE patient_id = ?
            """,
            (patientID,),
        )
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")

def grabPatient(patientID : int) -> Patient:
    if not databaseInitialized:
        return
    try:
        cursor = conn.execute(
            """
            SELECT patient_name, patient_email, patient_dob, patient_is_male FROM patients WHERE patient_id = ?
            """,
            (patientID,),
        )
        row = cursor.fetchone()
        if row is None:
            return Patient()
        else:
            patient = Patient()
            patient.patient_id = patientID
            patient.patient_name = row[0]
            patient.patient_email = row[1]
            patient.patient_dob = row[2]
            patient.patient_is_male = row[3]
            return patient
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        return Patient()

def insertDept(dept : Dept) -> Dept:
    if not databaseInitialized:
        return Dept()

    try:

        cursor = conn.execute(
            """
            INSERT INTO depts(dept_name, dept_building_wing, dept_budget)
            VALUES(?, ?, ?)
            """,
            (dept.dept_name, dept.dept_building_wing, dept.dept_budget),
        )

        conn.commit()
        print("new dept name: ", dept.dept_name)
        return dept

    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        return Dept()


def doctorTreatsPatient(patientID : int, doctorID : int):
    if not databaseInitialized:
        return

    try:
        cursor = conn.execute(
            """
            INSERT INTO treats(patient_id, doctor_id)
            VALUES (?, ?)
            """,
            (patientID, doctorID),
        )
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")



def isCorrectFormat(dateString) -> bool :
    if len(dateString) != 10:
        return False
    try:
        date.fromisoformat(dateString)
        return True
    except ValueError:
        return False