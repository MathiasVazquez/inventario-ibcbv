import os
import psycopg2

DATABASE_URL = os.getenv("DATABASE_URL")

print("Intentando conectar...")

conn = psycopg2.connect(DATABASE_URL)
print("Conexion exitosa")

conn.close()