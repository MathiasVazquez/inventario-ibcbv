import sqlite3

conn = sqlite3.connect('iglesia_inventario.db')
cursor = conn.cursor()
users = cursor.execute('SELECT id, username FROM Users').fetchall()

print("Usuarios en la base de datos:")
for user_id, username in users:
    print(f"  - ID: {user_id}, Usuario: {username}")

if not users:
    print("  No hay usuarios registrados")

conn.close()
