import sqlite3

import database

def main():
    print('Hello World')
    database.initDB()
    print(database.databaseInitialized)
    running = True
    p1 : database.Patient = database.Patient()

    #basic while loop.
    while(running):
        print("options:")
        print("1. Add patient")
        print("2. Remove patient")
        print("3. Display patients")
        print("4. Add doctor")
        print("5. Remove doctor")
        print("6. Display doctors")
        print("7. Add department")
        print("8. Remove department")
        print("9. Display departments")
        print("10. Update doctor")
        print("11. Update patient")
        print("12. Clear database")
        print("13. set doctor to treat patient")
        print("14. get patients treated by a doctor from ID.")
        print("15. set doctor to no longer treat patient.")
        print("16. does doctor treat patient?")
        print("17. list all departments.")
        print("0. Exit")

        userInput = input("Enter option: ").strip()

        try:
            num = int(userInput)
            match num:
                case 1:
                    patient = getPatientData()
                    database.insertPatient(patient)
                case 2:
                    userInput = input("Enter patient ID: ").strip();
                    try:
                        id = int(userInput)
                        database.deletePatient(id)
                    except ValueError:
                        print("invalid input.")
                case 3:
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

                case 4:
                    doctor = getDoctorData()
                    database.insertDoctor(doctor)
                case 5:
                    userInput = input("Enter doctor ID: ").strip()

                    id = int(userInput)
                    database.deleteDoctor(id)

                case 6:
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

                case 7:
                    dept = database.Dept()
                    userInput = input("Enter department name: ").strip()
                    dept.dept_name = userInput
                    userInput = input("Enter department building wing: ").strip()
                    dept.dept_building_wing = userInput
                    userInput = input("Enter department budget: ").strip()
                    dept.dept_budget = int(userInput)
                    database.insertDept(dept)
                case 8:
                    userInput = input("Enter department name: ").strip()
                    try:
                        database.deleteDepartment(userInput)
                    except sqlite3.IntegrityError:
                        print("can't delete a department that still has doctors. reassign them first.")
                case 9:
                    userInput = input("Enter department name: ").strip()
                    dept = database.getDepartment(userInput)
                    print(dept.dept_building_wing)
                    print(dept.dept_budget)
                case 10:
                    userInput = input("Enter doctor ID: ").strip()
                    id = int(userInput)
                    doctor = database.grabDoctor(id)
                    if doctor.doctor_id is None:
                        print("invalid doctor ID.")
                        continue
                    doctor = getDoctorData()
                    doctor.doctor_id = id
                    database.updateDoctor(doctor)
                case 11:
                    userInput = input("Enter patient ID: ").strip()
                    id = int(userInput)
                    patient = database.grabPatient(id)
                    if patient.patient_id is None:
                        print("invalid patient ID.")
                        continue
                    patient = getPatientData()
                    patient.patient_id = id
                    database.updatePatient(patient)
                case 12:
                    database.clearDatabase()
                    print("database cleared.")
                case 13:
                    userInput = ask("doctor id: ")
                    docid = int(userInput)
                    userInput = ask("patient id: ")
                    patid = int(userInput)
                    database.doctorNowTreatsPatient(patid, docid)
                case 14:
                    userInput = ask("doctor id: ")
                    docID = int(userInput)
                    patients = database.getPatientsTreatedByDoctor(docID)
                    for patient in patients:
                        print("Patient: ",
                              patient.patient_id, " ",
                              patient.patient_name, " ",
                              patient.patient_dob, " ",
                              patient.patient_email, " ",
                              patient.patient_is_male)
                case 15:
                    userInput = ask("doctor id: ")
                    docID = int(userInput)
                    userInput = ask("patient id: ")
                    patID = int(userInput)
                    database.doctorNoLongerTreatsPatient(patID, docID)
                case 16:
                    userInput = ask("doctor id: ")
                    docID = int(userInput)
                    userInput = ask("patient id: ")
                    patID = int(userInput)
                    treatsPatient : bool = database.doctorTreatsPatient(patID, docID)
                    if(treatsPatient):
                        print("yes.")
                    else:
                        print("no.")
                case 17:
                    depts = database.listofDepartments()
                    for dept in depts:
                        print(dept.dept_name, " ", dept.dept_building_wing, " ", dept.dept_budget)
                case 0:
                    running = False
                case _:
                    print("invalid input.")

        except ValueError:
            print("invalid input.")
            continue
        except sqlite3.Error as e:
            continue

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
