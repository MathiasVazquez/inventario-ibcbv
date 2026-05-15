import os
from dotenv import load_dotenv
import psycopg2
from datetime import datetime

load_dotenv()
DATABASE_URL = os.environ.get("DATABASE_URL")

conn = psycopg2.connect(DATABASE_URL)
cur = conn.cursor()

# Insertar una ofrenda de prueba
cur.execute(
    "INSERT INTO ofrendas (monto, fecha) VALUES (%s, %s)",
    (1000, datetime.now())
)
conn.commit()

# Verificar que se insertó
cur.execute("SELECT * FROM ofrendas;")
rows = cur.fetchall()
print("Datos de la tabla ofrendas:")
for row in rows:
    print(row)

cur.close()
conn.close()