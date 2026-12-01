import database
import seed
import sqlite3

testCount = 5
for i in range(testCount):
    num = i + 1

    print(f"================= Running test #{num} ======================")

    print("Resetting database..")
    seed.seedDB()

    try:
        database.runSql(f"sql/othertests/test{num}.sql", True)
    except sqlite3.Error as e:
        pass

    print("Press enter to continue")
    input()