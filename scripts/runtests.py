import database
import seed

database.clearDatabase()
seed.seedDB()

database.runSql("sql/testQueries.sql")