import sqlite3

from datetime import date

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
    conn = sqlite3.connect('database.db')
    print('Initializing database...')
    with open("schema.sql", "r") as file:
        text = file.read()
        conn.executescript(text)
        global databaseInitialized
        databaseInitialized = True


def destroyDB() :
    conn = sqlite3.connect('database.db')
    with open("clear.sql", "r") as file:
        text = file.read()
        conn.executescript(text)
        global databaseInitialized
        databaseInitialized = False

def insertPatient(patient : Patient) -> Patient:
    Patient()

    print("inserting patient...")

    try:

        conn = sqlite3.connect('database.db')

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
        raise e

def updatePatient(patient: Patient) -> Patient:
    if patient.patient_id is None:
        raise ValueError("patient id is None")
    try:
        conn = sqlite3.connect('database.db')
        if patient.patient_name is not None:
            print("Updating patient name...")
            cursor = conn.execute(
                """
                UPDATE patients SET patient_name = ? WHERE patient_id = ?
                """,
                (patient.patient_name, patient.patient_id),
            )
        if patient.patient_email is not None:
            cursor = conn.execute(
                """
                UPDATE patients SET patient_email = ? WHERE patient_id = ?
                """,
                (patient.patient_email, patient.patient_id),
            )
        if patient.patient_dob is not None:
            cursor = conn.execute(
                """
                UPDATE patients SET patient_dob = ? WHERE patient_id = ?
                """,
                (patient.patient_dob, patient.patient_id),
            )
        if patient.patient_is_male is not None:
            cursor = conn.execute(
                """
                UPDATE patients SET patient_is_male = ? WHERE patient_id = ?
                """,
                (patient.patient_is_male, patient.patient_id),
            )
        conn.commit()
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def insertDoctor(doctor : Doctor):

    if doctor.doctor_dept is None:
        raise ValueError("Tried to insert doctor with no department field.")
    if not departmentExists(doctor.doctor_dept):
        print("Tried to insert doctor with invalid department field.")
        raise sqlite3.IntegrityError("Tried to insert doctor with invalid department field.")

    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """
            INSERT INTO doctors (doctor_name, doctor_email, doctor_dob, doctor_is_male, doctor_salary)
            VALUES(?, ?, ?, ?, ?)
            """,
            (doctor.doctor_name, doctor.doctor_email, doctor.doctor_dob, doctor.doctor_is_male, doctor.doctor_salary),
        )

        newDoctorID = cursor.lastrowid
        doctor.doctor_id = newDoctorID

        cursor = conn.execute(
            "SELECT 1 FROM depts WHERE dept_name = ? LIMIT 1", (doctor.doctor_dept,)
        )

        exists = (cursor.fetchone() is not None)

        if not exists:
            raise sqlite3.IntegrityError(f"Tried to add doctor to department {doctor.doctor_dept} that does not exist.")
        else:
            cursor = conn.execute(
                """
                INSERT INTO in_dept(doctor_id, dept_name) 
                VALUES(?, ?)
                """,
                (doctor.doctor_id, doctor.doctor_dept,),
            )

        conn.commit()
        print("new doctor id: ", doctor.doctor_id)
        return doctor
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def updateDoctor(doctor: Doctor):
    if doctor.doctor_id is None:
        raise ValueError("doctor_id is None")
    try:
        conn = sqlite3.connect('database.db')
        if doctor.doctor_name is not None:
            cursor = conn.execute(
                """
                UPDATE doctors SET doctor_name = ? WHERE doctor_id = ?
                """,
                (doctor.doctor_name, doctor.doctor_id),
            )
        if doctor.doctor_email is not None:
            cursor = conn.execute(
                """
                UPDATE doctors SET doctor_email = ? WHERE doctor_id = ?
                """,
                (doctor.doctor_email, doctor.doctor_id),
            )
        if doctor.doctor_dob is not None:
            cursor = conn.execute(
                """
                UPDATE doctors SET doctor_dob = ? WHERE doctor_id = ?
                """,
                (doctor.doctor_dob, doctor.doctor_id),
            )
        if doctor.doctor_is_male is not None:
            cursor = conn.execute(
                """
                UPDATE doctors SET doctor_is_male = ? WHERE doctor_id = ?
                """,
                (doctor.doctor_is_male, doctor.doctor_id),
            )
        if doctor.doctor_salary is not None:
            cursor = conn.execute(
                """
                UPDATE doctors SET doctor_salary = ? WHERE doctor_id = ?
                """,
                (doctor.doctor_salary, doctor.doctor_id),
            )
        if doctor.doctor_dept is not None:
            if not departmentExists(doctor.doctor_dept):
                raise sqlite3.IntegrityError("Tried to update a doctor's department to one that does not exist in the database.")
            cursor = conn.execute(
                """
                UPDATE in_dept SET dept_name = ? WHERE doctor_id = ?
                """,
                (doctor.doctor_dept, doctor.doctor_id),
            )
        conn.commit()
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def deletePatient(patientID : int) :

    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """
            DELETE FROM patients WHERE patient_id = ?
            """,
            (patientID,),
        )
        cursor = conn.execute(
            """
            DELETE FROM treats WHERE patient_id = ?
            """,
            (patientID,),
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")

def deleteDoctor(doctorID : int) :
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """
            DELETE FROM doctors WHERE doctor_id = ?
            """,
            (doctorID,),
        )
        cursor = conn.execute(
            """
            DELETE FROM treats WHERE doctor_id = ?
            """,
            (doctorID,),
        )
        cursor = conn.execute(
            """
            DELETE
            FROM in_dept
            WHERE doctor_id = ?
            """,
            (doctorID,),
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def grabPatient(patientID : int) -> Patient:
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """
            SELECT patient_name, patient_email, patient_dob, patient_is_male FROM patients WHERE patient_id = ?
            """,
            (patientID,),
        )
        row = cursor.fetchone()
        if row is None:
            raise sqlite3.IntegrityError("This patient ID is not valid.")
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
        raise e

def grabDoctor(doctorID : int) -> Doctor:

    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """
            SELECT doctor_name, doctor_email, doctor_dob, doctor_is_male, doctor_salary FROM doctors WHERE doctor_id = ?
            """,
            (doctorID,),
        )
        row = cursor.fetchone()
        if row is None:
            return Doctor()
        else:
            doctor = Doctor()
            doctor.doctor_id = doctorID
            doctor.doctor_name = row[0]
            doctor.doctor_email = row[1]
            doctor.doctor_dob = row[2]
            doctor.doctor_is_male = row[3]
            doctor.doctor_salary = row[4]

        print("getting doctor dept..")

        cursor = conn.execute(
            """
            SELECT dept_name FROM in_dept WHERE doctor_id = ?
            """,
            (doctorID,),
        )
        row = cursor.fetchone()
        if row is None:
            raise sqlite3.IntegrityError("The doctor ID you attempted to query is not valid.")
        else:
            doctor.doctor_dept = row[0]

        return doctor

    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def doctorExists(doctorID : int) -> bool:
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """SELECT 1 FROM doctors WHERE doctor_id = ? LIMIT 1""", (doctorID,),
        )
        return (cursor.fetchone() is not None)
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def patientExists(patientID : int) -> bool:
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """SELECT 1 FROM patients WHERE patient_id = ? LIMIT 1""", (patientID,),
        )
        return (cursor.fetchone() is not None)
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def insertDept(dept : Dept) -> Dept:

    try:
        conn = sqlite3.connect('database.db')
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
        raise e

def updateDept(dept : Dept) -> Dept:

    if not departmentExists(dept.dept_name):
        print(f"tried to update a department \"{dept.dept_name}\" that does not exist")
        return Dept()

    try:
        conn = sqlite3.connect('database.db')

        if dept.dept_building_wing is not None:
            cursor = conn.execute(
                """
                UPDATE depts SET dept_building_wing = ? WHERE dept_name = ?
                """,
                (dept.dept_building_wing, dept.dept_name,),
            )

        if dept.dept_budget is not None:
            cursor = conn.execute(
                """
                UPDATE depts SET dept_budget = ? WHERE dept_name = ?
                """,
                (dept.dept_budget, dept.dept_name,),
            )

        conn.commit()

        return dept

    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def getDepartment(deptName : str) -> Dept:

    if not departmentExists(deptName):
        return Dept()

    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """
            SELECT dept_building_wing, dept_budget FROM depts WHERE dept_name = ?
            """,
            (deptName,),
        )
        row = cursor.fetchone()
        if row is None:
            raise sqlite3.IntegrityError(f"The dept name {deptName} does not exist in the database.")
        dept = Dept()
        dept.dept_name = deptName
        dept.dept_building_wing = row[0]
        dept.dept_budget = row[1]
        return dept
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def deleteDepartment(deptName : str) :

    if not departmentExists(deptName):
        return

    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """
            DELETE FROM in_dept WHERE dept_name = ?
            """,
            (deptName,),
        )
        cursor = conn.execute(
            """
            DELETE FROM depts WHERE dept_name = ?
            """,
            (deptName,),
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def departmentExists(deptName : str) -> bool :
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """SELECT 1 FROM depts WHERE dept_name = ? LIMIT 1""", (deptName,),
        )
        return (cursor.fetchone() is not None)
    except sqlite3.Error as e:
        return False

def doctorTreatsPatient(patientID: int, doctorID: int) -> bool :
    if not patientExists(patientID):
        return False
    if not doctorExists(doctorID):
        return False
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """
            SELECT 1 FROM treats WHERE doctor_id = ? AND patient_id = ? LIMIT 1
            """,
            (doctorID, patientID),
        )
        return (cursor.fetchone() is not None)
    except sqlite3.Error as e:
        return False

def doctorNowTreatsPatient(patientID : int, doctorID : int):

    if not doctorExists(doctorID):
        print("doctor does not exist at id: ", doctorID)
        return

    if not patientExists(patientID):
        print("patient does not exist at id: ", patientID)
        return

    if doctorTreatsPatient(patientID, doctorID):
        print("doctor already treats this patient.")
        return

    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """
            INSERT INTO treats(patient_id, doctor_id)
            VALUES (?, ?)
            """,
            (patientID, doctorID),
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def doctorNoLongerTreatsPatient(patientID : int, doctorID : int):

    if not doctorTreatsPatient(patientID, doctorID):
        return

    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """
            DELETE FROM treats WHERE patient_id = ? AND doctor_id = ?
            """,
            (patientID, doctorID),
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def getPatientsTreatedByDoctor(doctorID : int) -> list[Patient]:
    if not doctorExists(doctorID):
        return []
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """
            SELECT patient_id, patient_name, patient_email, patient_dob, patient_is_male
            FROM patients
            WHERE patient_id in (SELECT patient_id FROM treats WHERE doctor_id = ?)
            ORDER BY patient_name
            """,
            (doctorID,),
        )
        rows = cursor.fetchall()
        patients = []
        for row in rows:
            patient = Patient()
            patient.patient_id = row[0]
            patient.patient_name = row[1]
            patient.patient_email = row[2]
            patient.patient_dob = row[3]
            patient.patient_is_male = row[4]
            patients.append(patient)
        return patients

    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def listofDepartments() -> list[Dept]:
    try:
        conn = sqlite3.connect('database.db')
        cursor = conn.execute(
            """
            SELECT dept_name, dept_building_wing, dept_budget FROM depts
            """
        )
        rows = cursor.fetchall()
        departments = []
        for row in rows:
            dept = Dept()
            dept.dept_name = row[0]
            dept.dept_building_wing = row[1]
            dept.dept_budget = row[2]
            departments.append(dept)
        return departments
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        raise e

def isCorrectFormat(dateString) -> bool :
    if len(dateString) != 10:
        return False
    try:
        date.fromisoformat(dateString)
        return True
    except ValueError:
        return False

def clearDatabase():
    try:
        with sqlite3.connect("database.db") as conn:
            with open("clear.sql", "r") as f:
                conn.executescript(f.read())
                initDB()

    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        return
