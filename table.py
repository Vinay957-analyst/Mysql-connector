import mysql.connector as SQLC

database = SQLC.connect(
    host='localhost',
    user='root',
    password='mysql',
    database='accounts'
)

cursor = database.cursor()

# ACCOUNT TABLE
table_query = """
CREATE TABLE IF NOT EXISTS ACCOUNT(
    ACCOUNT BIGINT NOT NULL,
    PASSWORD VARCHAR(30) NOT NULL,
    PRIMARY KEY(ACCOUNT)
);
"""
cursor.execute(table_query)

# USER TABLE
user_table = """
CREATE TABLE IF NOT EXISTS USER(
    USER_NAME VARCHAR(30) NOT NULL,
    EMAIL VARCHAR(40) NOT NULL,
    ACCOUNT BIGINT NOT NULL,
    AMOUNT BIGINT,
    FOREIGN KEY(ACCOUNT) REFERENCES ACCOUNT(ACCOUNT)
);
"""
cursor.execute(user_table)

# TRANSACTION TABLE
transaction_table = """
CREATE TABLE IF NOT EXISTS TRANSACTION(
    TRANSACTIONTYPE BIGINT NOT NULL,
    AMOUNT INT,
    ACCOUNT BIGINT NOT NULL,
    FOREIGN KEY(ACCOUNT) REFERENCES ACCOUNT(ACCOUNT)
);
"""
cursor.execute(transaction_table)

database.commit()
print(database)
print(cursor)
print("Table created successfully")
