import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="edu_center"
)

cursor = db.cursor()

student_id = int(input("Talaba ID raqamini kiriting: "))

sql = "SELECT id, ism, familiya, yosh FROM students WHERE id = %s"
cursor.execute(sql, (student_id,))

result = cursor.fetchone()

if result:
    print(f"ID: {result[0]}")
    print(f"Ism: {result[1]}")
    print(f"Familiya: {result[2]}")
    print(f"Yosh: {result[3]}")
else:
    print("Talaba topilmadi!")

cursor.close()
db.close()