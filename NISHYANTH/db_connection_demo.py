import sqlite3


try:
    #connect to the database
    connection = sqlite3.connect('nishyanth_db.db')
    cursor = connection.cursor()

    #select and print data
    cursor.execute("SELECT * FROM student")
    print("Student in the database:")
    for row in cursor.fetchall():
        print(row)

except sqlite3.Error as e:
    print(f"Sqlite error: {e}")
finally:
    if connection:
        connection.close()
