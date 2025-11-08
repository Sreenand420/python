import sqlite3

try:
    connection = sqlite3.connect("sreenand_db.db")
    cursor = connection.cursor()
    insert_data_query = """
        INSERT INTO students(name,email,course,cgpa) VALUES (?,?,?,?)
        """
    student_records = [
        ("Kiran","kiran8@gmail.com","ECE",7.8),
        ("chitra","chitra0@gmail.com","AIML",9.8),
        ("Prakash","pra8987@gmail.com","AI&DS",8.6),
        ("kavitha","kavitha7@gmail.com","CSE",8.8)
        ]
    cursor.executemany(insert_data_query,student_records)
    connection.commit()
    print("All Student Records Inserted Successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()