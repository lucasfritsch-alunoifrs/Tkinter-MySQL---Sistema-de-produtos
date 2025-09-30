import mysql.connector


conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="preencher"
)

cursor = conn.cursor()

with open("modelo.sql", "r", encoding="utf-8") as f:
    sql_script = f.read()

for comando in sql_script.split(";"):
    comando = comando.strip()
    if comando:
        cursor.execute(comando)

conn.commit()
cursor.close()
conn.close()
print("criou o banco")
