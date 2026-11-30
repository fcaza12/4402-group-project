# Run test queries and print data
def initDB() :
    conn = connect()
    print('Initializing database...')
    with open("sql/schema.sql", "r") as file:
        text = file.read()
        conn.executescript(text)
        global databaseInitialized
        databaseInitialized = True
    conn.close()