import sqlite3
import database

def main():
    database.initDB()
    running = True

    while(running):
        print()
        print("who are you?")
        print("1. receptionist")
        print("2. administrator")
        print("3. doctor")
        print("0. exit")

        userInput = ask("Enter a number: ")

        try:
            choice = int(userInput)
            match choice:
                case 1:
                    receptionist()
                case 2:
                    administrator()
                case 3:
                    doctor()
                case 0:
                    running = False
                case _:
                    print("invalid input.")
        except (ValueError, TypeError):
            print("invalid input.")
            continue

# ---------------------------------------------------------------- user interfaces

def receptionist():
    running = True

    while running:
        try:
            print()
            print("receptionist options:")
            print("1. display patient")
            print("2. display doctor")
            print("3. display department")
            print("4. display patients treated by a doctor from ID.")
            print("5. display all departments.")
            print("6. display if doctor treats patient.")
            print("7. display all patients.")
            print("8. display all doctors.")
            print("0. back")
            userInput = ask("Enter a number: ")
            choice = int(userInput)
            match choice:
                case 1:
                    displayPatient()
                case 2:
                    displayDoctor()
                case 3:
                    displayDepartment()
                case 4:
                    displayPatientsOfDoctor()
                case 5:
                    displayAllDepartments()
                case 6:
                    displayDoctorTreatsPatient()
                case 7:
                    displayAllPatients()
                case 8:
                    displayAllDoctors()
                case 0:
                    running = False
                case _:
                    print("invalid input.")
        except (ValueError, TypeError):
            print("invalid input.")
            continue
        except sqlite3.Error as e:
            continue

def administrator():
    running = True

    while running:
        try:
            print()
            print("administrator options:")
            print("1. add patient")
            print("2. update patient")
            print("3. remove patient")
            print("4. add doctor")
            print("5. update doctor")
            print("6. remove doctor")
            print("7. add department")
            print("8. remove department")
            print("9. display patient")
            print("10. display doctor")
            print("11. display department")
            print("12. display all departments.")
            print("13. display patients treated by a doctor from ID.")
            print("14. display if doctor treats patient.")
            print("15. display all patients.")
            print("16. display all doctors.")
            print("17. clear database")
            print("0. back")
            userInput = ask("Enter a number: ")
            choice = int(userInput)
            match choice:
                case 1:
                    addPatient()
                case 2:
                    updatePatient()
                case 3:
                    removePatient()
                case 4:
                    addDoctor()
                case 5:
                    updateDoctor()
                case 6:
                    removeDoctor()
                case 7:
                    addDepartment()
                case 8:
                    removeDepartment()
                case 9:
                    displayPatient()
                case 10:
                    displayDoctor()
                case 11:
                    displayDepartment()
                case 12:
                    displayAllDepartments()
                case 13:
                    displayPatientsOfDoctor()
                case 14:
                    displayDoctorTreatsPatient()
                case 15:
                    displayAllPatients()
                case 16:
                    displayAllDoctors()
                case 17:
                    database.clearDatabase()
                    print("database cleared.")
                case 0:
                    running = False
                case _:
                    print("invalid input.")
        except (ValueError, TypeError):
            print("invalid input.")
            continue
        except sqlite3.Error as e:
            continue

def doctor():
    running = True

    while running:
        try:
            print()
            print("doctor options:")
            print("1. set doctor to treat patient")
            print("2. set doctor to no longer treat patient.")
            print("3. display patients treated by a doctor from ID.")
            print("4. display if doctor treats patient.")
            print("5. display patient")
            print("6. display doctor")
            print("7. display department")
            print("8. display all departments.")
            print("9. display all patients.")
            print("10. display all doctors.")
            print("0. back")
            userInput = ask("Enter a number: ")
            choice = int(userInput)
            match choice:
                case 1:
                    startTreating()
                case 2:
                    stopTreating()
                case 3:
                    displayPatientsOfDoctor()
                case 4:
                    displayDoctorTreatsPatient()
                case 5:
                    displayPatient()
                case 6:
                    displayDoctor()
                case 7:
                    displayDepartment()
                case 8:
                    displayAllDepartments()
                case 9:
                    displayAllPatients()
                case 10:
                    displayAllDoctors()
                case 0:
                    running = False
                case _:
                    print("invalid input.")
        except (ValueError, TypeError):
            print("invalid input.")
            continue
        except sqlite3.Error as e:
            continue

# ---------------------------------------------------------------- actions
# each of these is one of the old menu options, moved into its own function
# so the menus above can share them.

def addPatient():
    patient = getPatientData()
    database.insertPatient(patient)

def updatePatient():
    userInput = input("Enter patient ID: ").strip()
    id = int(userInput)
    database.grabPatient(id)  # raises if the ID is not valid
    patient = getPatientData()
    patient.patient_id = id
    database.updatePatient(patient)

def removePatient():
    userInput = input("Enter patient ID: ").strip()
    id = int(userInput)
    database.deletePatient(id)

def displayPatient():
    userInput = input("Enter patient ID: ").strip()
    id = int(userInput)
    patient : database.Patient = database.grabPatient(id)
    print(patient.patient_name)
    print(patient.patient_email)
    print(patient.patient_dob)
    if patient.patient_is_male == 0:
        print("Female")
    else:
        print("Male")

def addDoctor():
    doctor = getDoctorData()
    database.insertDoctor(doctor)

def updateDoctor():
    userInput = input("Enter doctor ID: ").strip()
    id = int(userInput)
    database.grabDoctor(id)  # raises if the ID is not valid
    doctor = getDoctorData()
    doctor.doctor_id = id
    database.updateDoctor(doctor)

def removeDoctor():
    userInput = input("Enter doctor ID: ").strip()
    id = int(userInput)
    database.deleteDoctor(id)

def displayDoctor():
    userInput = input("Enter doctor ID: ").strip()
    id = int(userInput)
    doctor = database.grabDoctor(id)
    print(doctor.doctor_name)
    print(doctor.doctor_email)
    print(doctor.doctor_dob)
    if doctor.doctor_is_male == 0:
        print("Female")
    else:
        print("Male")
    print(doctor.doctor_salary)
    print(doctor.doctor_dept)

def addDepartment():
    dept = database.Dept()
    userInput = input("Enter department name: ").strip()
    dept.dept_name = userInput
    userInput = input("Enter department building wing: ").strip()
    dept.dept_building_wing = userInput
    userInput = input("Enter department budget: ").strip()
    dept.dept_budget = int(userInput)
    database.insertDept(dept)

def removeDepartment():
    userInput = input("Enter department name: ").strip()
    try:
        database.deleteDepartment(userInput)
    except sqlite3.IntegrityError:
        print("can't delete a department that still has doctors. reassign them first.")

def displayDepartment():
    userInput = input("Enter department name: ").strip()
    dept = database.getDepartment(userInput)
    print(dept.dept_building_wing)
    print(dept.dept_budget)

def displayAllDepartments():
    depts = database.listofDepartments()
    for dept in depts:
        print(dept.dept_name, " ", dept.dept_building_wing, " ", dept.dept_budget)

def displayAllPatients():
    patients = database.listOfPatients()
    for patient in patients:
        print("Patient: ",
              patient.patient_id, " ",
              patient.patient_name, " ",
              patient.patient_dob, " ",
              patient.patient_email, " ",
              patient.patient_is_male)

def displayAllDoctors():
    doctors = database.listOfDoctors()
    for doctor in doctors:
        print("Doctor: ",
              doctor.doctor_id, " ",
              doctor.doctor_name, " ",
              doctor.doctor_dob, " ",
              doctor.doctor_email, " ",
              doctor.doctor_is_male, " ",
              doctor.doctor_salary)

def startTreating():
    userInput = ask("doctor id: ")
    docid = int(userInput)
    userInput = ask("patient id: ")
    patid = int(userInput)
    database.doctorNowTreatsPatient(patid, docid)

def stopTreating():
    userInput = ask("doctor id: ")
    docID = int(userInput)
    userInput = ask("patient id: ")
    patID = int(userInput)
    database.doctorNoLongerTreatsPatient(patID, docID)

def displayPatientsOfDoctor():
    userInput = ask("doctor id: ")
    docID = int(userInput)
    patients = database.getPatientsTreatedByDoctor(docID)
    print("printing patients of doctor ", len(patients))
    for patient in patients:
        print("Patient: ",
              patient.patient_id, " ",
              patient.patient_name, " ",
              patient.patient_dob, " ",
              patient.patient_email, " ",
              patient.patient_is_male)

def displayDoctorTreatsPatient():
    userInput = ask("doctor id: ")
    docID = int(userInput)
    userInput = ask("patient id: ")
    patID = int(userInput)
    treatsPatient : bool = database.doctorTreatsPatient(patID, docID)
    if(treatsPatient):
        print("yes.")
    else:
        print("no.")


def ask(prompt : str):
    value = input(prompt).strip()
    return value or None

def getPatientData() -> database.Patient:
    p1 : database.Patient = database.Patient()
    print("enter fields. press enter if you wish to keep a field blank.")
    userInput = ask("Enter patient name: ")
    p1.patient_name = userInput
    userInput = ask("Enter patient email: ")
    p1.patient_email = userInput
    userInput = ask("Enter patient dob: ")
    p1.patient_dob = userInput
    userInput = ask("Enter patient gender (M/F): ")
    if(userInput == "M"):
        userInput = 1
    elif (userInput == "F"):
        userInput = 0
    p1.patient_is_male = userInput
    return p1

def getDoctorData() -> database.Doctor:
    d1 : database.Doctor = database.Doctor()
    userInput = ask("Enter doctor name: ")
    d1.doctor_name = userInput
    userInput = ask("Enter doctor email: ")
    d1.doctor_email = userInput
    userInput = ask("Enter doctor dob: ")
    d1.doctor_dob = userInput
    userInput = ask("Enter doctor gender (M/F): ")
    if(userInput == "M"):
        userInput = 1
    elif (userInput == "F"):
        userInput = 0
    d1.doctor_is_male = userInput
    userInput = ask("Enter doctor department name: ")
    d1.doctor_dept = userInput
    userInput = ask("Enter doctor salary: ")
    d1.doctor_salary = int(userInput) if userInput is not None else None
    return d1

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()
