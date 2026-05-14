import sqlite3

# Conectar a la base de datos
conn = sqlite3.connect('iglesia_inventario.db')
cursor = conn.cursor()

# Obtener las ofrendas registradas
cursor.execute('''SELECT Ofrendas.monto, Ofrendas.fecha, Users.username
                   FROM Ofrendas
                   JOIN Users ON Ofrendas.usuario_id = Users.id''')
ofrendas = cursor.fetchall()

# Mostrar las ofrendas
for ofrenda in ofrendas:
    print(f"Monto: {ofrenda[0]}, Fecha: {ofrenda[1]}, Usuario: {ofrenda[2]}")

# Cerrar la conexión
conn.close()