import mysql.connector

try:
    con = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="your_root0484",
        database="student_management.py"
    )

    if con.is_connected():
        print("Connection Success")

except mysql.connector.Error as e:
    print("Connection Failed:", e)