import sqlite3

try:
    connection = sqlite3.connect("nishyanth_db.db")
    cursor = connection.cursor()
    insert_data_query = """
        INSERT INTO student(name,email,course,cgpa) VALUES (?,?,?,?)
        """
    student_records = [
        ("Nishyanth", "nish@gmail.com", "MCA", 5.9),
        ("nax", "krish@gmail.com", "AIML", 6.9),
        ("joker", "joker@gmail.com", "AIDS", 7.2),
        ("uth", "dhe@gmail.com", "MECH", 8.8),
        ]
    cursor.executemany(insert_data_query, student_records)
    connection.commit()
    print("All Student Records Inserted successfully")
except sqlite3.Error as error:
    print(error)
finally:
    cursor.close()
    connection.close()