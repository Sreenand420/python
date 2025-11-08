import sqlite3

try:
    connection = sqlite3.connect("sreenand_db.db")
    cursor = connection.cursor()
    filter_query ="SELECT name, email,course,cgpa FROM students where course = ?"
    filter_value = ('btech',)
    cursor.execute(filter_query,filter_value)
    result = cursor.fetchall()
    for row in result:
        print(row)
        
