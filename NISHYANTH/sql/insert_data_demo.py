import sqlite3

try:
    connection = sqlite3.connect("nishyanth_db.db")
    cursor = connection.cursor()
    insert_data_query = """
        INSERT INTO student(name,email,course,cgpa) VALUES (?,?,?,?)
        """
    student_data = ("nishyanth", "nishyanth@gmail.com", "MCA", 5.9)
    cursor.execute(insert_data_query, student_data)
    connection.commit();
    print("student data Inserted successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()
