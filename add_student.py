import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="edu_center"
)

cursor = db.cursor()

ism = input("Ism: ")
familiya = input("Familiya: ")
yosh = int(input("Yosh: "))

sql = "INSERT INTO students (ism, familiya, yosh) VALUES (%s, %s, %s)"
val = (ism, familiya, yosh)

cursor.execute(sql, val)
db.commit()

print("Talaba muvaffaqiyatli qo'shildi!")

cursor.close()
db.close()