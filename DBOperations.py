import mysql.connector
mydb = mysql.connector.connect()

mycursor = mydb.cursor()

mycursor.execute("SELECT * FROM users")

mydb.commit()
mydb.close()

print("Done!!!")

