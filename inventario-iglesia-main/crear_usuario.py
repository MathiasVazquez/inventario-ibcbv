import os
import psycopg2
from psycopg2.extras import RealDictCursor
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()

DATABASE_URL = os.getenv("DATABASE_URL")

conn = psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)
cursor = conn.cursor()

username = "admin"
password_plano = "123456"
password_hash = bcrypt.generate_password_hash(password_plano).decode("utf-8")

cursor.execute(
    "INSERT INTO Users (username, password) VALUES (%s, %s)",
    (username, password_hash)
)

conn.commit()
conn.close()

print("Usuario creado correctamente")