# probar_supabase.py
import os
from dotenv import load_dotenv
import psycopg2

# Cargar variables de .env automáticamente
load_dotenv()

# Tomar la URL correcta de Supabase desde tu .env
DATABASE_URL = os.environ.get("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("La variable de entorno DATABASE_URL no está definida.")

try:
    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    # Ejemplo: listar todas las ofrendas
    cur.execute("SELECT * FROM ofrendas;")
    rows = cur.fetchall()

    print("Datos de la tabla ofrendas:")
    for row in rows:
        print(row)

    cur.close()
    conn.close()

except Exception as e:
    print("Error conectando a la base de datos:", e)

