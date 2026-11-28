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
                    try:
                        id = int(userInput)
                        patient : database.Patient = database.grabPatient(id)
                        print(patient.patient_name)
                        print(patient.patient_email)
                        print(patient.patient_dob)
                        if patient.patient_is_male == 0:
                            print("Female")
                        else:
                            print("Male")
                    except ValueError:
                        print("invalid input.")
                case 4:
                    doctor = getDoctorData()
                    database.insertDoctor(doctor)
                case 5:
                    userInput = input("Enter doctor ID: ").strip()
                    try:
                         id = int(userInput)
                         database.deleteDoctor(id)
                    except ValueError:
                        print("invalid input.")
                case 6:
                    userInput = input("Enter doctor ID: ").strip()
                    try:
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
                    except ValueError:
                        print("invalid input.")
                case 7:
                    dept = database.Dept()
                    userInput = input("Enter department name: ").strip()
                    dept.dept_name = userInput
                    userInput = input("Enter department building wing: ").strip()
                    dept.dept_building_wing = userInput
                    userInput = input("Enter department budget: ").strip()
                    dept.dept_budget = userInput
                    database.insertDept(dept)
                case 8:
                    userInput = input("Enter department name: ").strip()
                    database.deleteDepartment(userInput)
                case 9:
                    userInput = input("Enter department name: ").strip()
                    dept = database.getDepartment(userInput)
                    print(dept.dept_building_wing)
                    print(dept.dept_budget)
                case 0:
                    running = False
                case _:
                    print("invalid input.")

        except ValueError:
            print("invalid input.")

def getPatientData() -> database.Patient:
    p1 : database.Patient = database.Patient()
    userInput = input("Enter patient name: ").strip()
    p1.patient_name = userInput
    userInput = input("Enter patient email: ").strip()
    p1.patient_email = userInput
    userInput = input("Enter patient dob: ").strip()
    if not database.isCorrectFormat(userInput):
        print("invalid input. assuming 2000-01-01.")
        userInput = "2000-01-01"
    p1.patient_dob = userInput
    userInput = input("Enter patient gender (M/F): ").strip()
    if(userInput == "M"):
        userInput = 1
    elif (userInput == "F"):
        userInput = 0
    else:
        print("invalid input. assuming male.")
        userInput = 1
    p1.patient_is_male = userInput
    return p1

def getDoctorData() -> database.Doctor:
    d1 : database.Doctor = database.Doctor()
    userInput = input("Enter doctor name: ").strip()
    d1.doctor_name = userInput
    userInput = input("Enter doctor email: ").strip()
    d1.doctor_email = userInput
    userInput = input("Enter doctor dob: ").strip()
    if not database.isCorrectFormat(userInput):
        print("invalid input. assuming 2000-01-01.")
        userInput = "2000-01-01"
    d1.doctor_dob = userInput
    userInput = input("Enter doctor gender (M/F): ").strip()
    if(userInput == "M"):
        userInput = 1
    elif (userInput == "F"):
        userInput = 0
    else:
        print("invalid input. assuming male.")
        userInput = 1
    d1.doctor_is_male = userInput
    userInput = input("Enter doctor department name: ").strip()
    d1.doctor_dept = userInput
    userInput = input("Enter doctor salary: ").strip()
    try:
        d1.doctor_salary = int(userInput)
    except ValueError:
        print("invalid input. assuming 100,000")
        d1.doctor_salary = 100000
    return d1

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()
