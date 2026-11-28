import database

def main():
    print('Hello World')
    database.initDB()
    print(database.databaseInitialized)
    running = True
    p1 : database.Patient = database.Patient()

    #basic while loop.
    while(running):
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
        database.insertPatient(p1)

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()
