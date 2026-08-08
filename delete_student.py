import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="edu_center"
)

cursor = db.cursor()

student_id = int(input("Talaba ID raqamini kiriting: "))

cursor.execute("SELECT id FROM students WHERE id = %s", (student_id,))
result = cursor.fetchone()

if result:
    cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
    db.commit()
    print("Talaba muvaffaqiyatli o'chirildi!")
else:
    print("Bunday ID li talaba topilmadi!")

cursor.close()
db.close()