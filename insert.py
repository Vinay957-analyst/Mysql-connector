import mysql.connector as SQLC

database = SQLC.connect(
    host='localhost',
    user='root',
    password='mysql',
    database='accounts'
)

# create cursor
cursor = database.cursor()

# INSERT INTO ACCOUNT
table_query = "INSERT INTO ACCOUNT (ACCOUNT, PASSWORD) VALUES (%s, %s);"
account_values = [
    (101, 'pass101'),
    (102, 'pass102'),
    (103, 'pass103')
]
cursor.executemany(table_query, account_values)

# INSERT INTO USER
user_table = "INSERT INTO `USER` (USER_NAME, EMAIL, ACCOUNT, AMOUNT) VALUES (%s, %s, %s, %s);"
user_values = [
    ("Vinay", "vinay@gmail.com", 101, 5000),
    ("Kiran", "kiran@gmail.com", 102, 7000),
    ("Rahul", "rahul@gmail.com", 103, 9000)
]
cursor.executemany(user_table, user_values)

# INSERT INTO TRANSACTION
transaction_table = "INSERT INTO `TRANSACTION` (TRANSACTIONTYPE, AMOUNT, ACCOUNT) VALUES (%s, %s, %s);"
transaction_values = [
    (1, 2000, 101),
    (2, 1500, 102),
    (1, 3000, 103)
]
cursor.executemany(transaction_table, transaction_values)

database.commit()
print("successfully executed")
