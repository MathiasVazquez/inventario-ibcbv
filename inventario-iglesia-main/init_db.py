import os
import psycopg2
from psycopg2.extras import RealDictCursor
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()

from dotenv import load_dotenv
import os

load_dotenv()  # Carga las variables del archivo .env

DATABASE_URL = os.getenv("DATABASE_URL")
SECRET_KEY = os.getenv("SECRET_KEY")

if not DATABASE_URL:
    raise Exception("Debes definir DATABASE_URL en las variables de entorno")

# Cargar la URL de la base de datos desde variable de entorno
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise Exception("Debes definir DATABASE_URL en las variables de entorno")

# Conectar a Supabase
conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)
cursor = conn.cursor()

# Crear tabla Users
cursor.execute("""
CREATE TABLE IF NOT EXISTS Users (
    id SERIAL PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);
""")

# Crear tabla Ofrendas
cursor.execute("""
CREATE TABLE IF NOT EXISTS Ofrendas (
    id SERIAL PRIMARY KEY,
    monto NUMERIC NOT NULL,
    fecha TIMESTAMP DEFAULT NOW(),
    usuario_id INTEGER REFERENCES Users(id)
);
""")

# Crear tabla Historial
cursor.execute("""
CREATE TABLE IF NOT EXISTS Historial (
    id SERIAL PRIMARY KEY,
    usuario TEXT,
    fecha TIMESTAMP DEFAULT NOW(),
    accion TEXT,
    tabla TEXT,
    registro_id INTEGER,
    valor_anterior TEXT,
    valor_nuevo TEXT
);
""")

# Insertar usuario de ejemplo con contraseña cifrada
password_hash = bcrypt.generate_password_hash("123456").decode('utf-8')
cursor.execute("""
INSERT INTO Users (username, password)
VALUES (%s, %s)
ON CONFLICT (username) DO NOTHING
""", ("admin", password_hash))

conn.commit()
cursor.close()
conn.close()

print("Tablas creadas y usuario de ejemplo insertado ✅")