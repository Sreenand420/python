import sqlite3

try:
    connection = sqlite3.connect("sreenand_db.db")
    cursor = connection.cursor()
    create_table_query = """
        CREATE TABLE students(
        rollno INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHER(40),
        email VARCHER(40),
        course VARCHER(10),
        cgpa DECIMAL(10,2))
        """
    cursor.execute(create_table_query)
    print("Table Created Successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()