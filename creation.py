import mysql.connector as SQLC

database = SQLC.connect(
    host = 'localhost',
    user = 'root',
    password = 'mysql'

)
# create cursor
cursor = database.cursor()
sql_statement = "CREATE DATABASE ACCOUNTS;"
cursor.execute(sql_statement)

database.commit()
print(database)
print(cursor)
print("database created successfully")