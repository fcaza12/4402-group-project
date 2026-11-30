import database
import seed

database.clearDatabase()
seed.seedDB()

testCount = 1
for i in range(testCount):
    num = i + 1
    print(f"Running test #{num}")
    database.runSql(f"sql/tests/test{num}.sql", True)
