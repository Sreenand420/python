import sqlite3

try:
    # connect to the database
    connection = sqlite3.connect('sreenand_db.db')
    cursor = connection.cursor()

    #Select and print data
    cursor.execute("SELECT * FROM student")
    print("Students in the database:")
    for row in cursor. fetchall():
        print(row)
except sqlite3.Error as e:
    print(f"SQLite error: {e}")
finally:
    if connection:
        connection.close()

