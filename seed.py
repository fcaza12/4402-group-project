# Library for seeding the database
import database
from faker import Faker
import random

fake = Faker()

departmentNames = ["cardiology", "oncology", "pediatrics", "emergency", "neurology", "radiology", "icu"]
buildingWings = ["A", "B", "C"]
depts : list[database.Dept] = []
patients : list[database.Patient] = []
doctors : list[database.Doctor] = []

def seedDB():
    fake.seed_instance(1111)
    fake.unique.clear()
    random.seed(1111)

    depts.clear()
    patients.clear()
    doctors.clear()

    database.clearDatabase()
    seedDepartments()
    seedPatients()
    seedDoctors()
    seedTreats()

def seedDepartments():
    for _ in range(len(departmentNames)):
        dept : database.Dept = database.Dept()
        dept.dept_name = departmentNames[_]
        dept.dept_budget = fake.random_int(100000000, 700000000)
        dept.dept_building_wing = buildingWings[_ % len(buildingWings)]
        depts.append(database.insertDept(dept))


def seedPatients():
    for _ in range(100):
        patient : database.Patient = database.Patient()
        patient.patient_name = fake.name()
        patient.patient_dob = fake.date_of_birth().strftime("%Y-%m-%d")
        patient.patient_email = fake.unique.email()
        patient.patient_is_male = bool(_ % 2)
        patients.append(database.insertPatient(patient))

def seedDoctors():
    for _ in range(25):
        doctor: database.Doctor = database.Doctor()
        doctor.doctor_name = fake.name()
        doctor.doctor_dob = fake.date_of_birth().strftime("%Y-%m-%d")
        doctor.doctor_email = fake.unique.email()
        doctor.doctor_is_male = bool(_ % 2)
        doctor.doctor_salary = fake.random_int(100000, 1000000)
        doctor.doctor_dept = departmentNames[_ % len(departmentNames)]
        doctors.append(database.insertDoctor(doctor))

def seedTreats():
    for _ in range(len(patients)):
        patient: database.Patient = patients[_]
    #    print(_)
        for __ in range(random.randint(1, 3)):
            doctor: database.Doctor = doctors[random.randint(0, len(doctors) - 1)]
            database.doctorNowTreatsPatient(patient.patient_id, doctor.doctor_id)