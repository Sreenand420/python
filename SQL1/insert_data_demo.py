import sqlite3
from multiprocessing.forkserver import connect_to_new_process

try:
    connection = sqlite3.connect("sreenand_db.db")
    cursor = connection.cursor()
    insert_data_query = """
        INSERT INTO students(name,email,course,cgpa) VALUES (?,?,?,?)
        """
    student_data = ("Sreenand","sreenand4@gmail.com","AIML","8.9")
    cursor.execute(insert_data_query,student_data)
    connection.commit()
    print("Student Data Inserted Successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()