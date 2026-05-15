from flask import Flask, render_template, request, redirect, session
from flask_bcrypt import Bcrypt
from flask_login import LoginManager, login_user, login_required, logout_user, current_user, UserMixin
from datetime import datetime
import os
import sqlite3
<<<<<<< HEAD
import psycopg2
from psycopg2.extras import RealDictCursor
=======
>>>>>>> 2fddc01 (Proyecto Flask + Supabase listo para deploy en Vercel)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'iglesia_inventario.db')

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "mi_clave_secreta")
app.config['PERMANENT_SESSION_LIFETIME'] = 600
app.config['SESSION_REFRESH_EACH_REQUEST'] = True

bcrypt = Bcrypt(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


class User(UserMixin):
    def __init__(self, id, username, password):
        self.id = id
        self.username = username
        self.password = password


<<<<<<< HEAD
=======
# ===================== HISTORIAL =====================
def insertar_historial(usuario, accion, tabla, registro_id, valor_anterior, valor_nuevo):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO Historial (usuario, accion, tabla, registro_id, valor_anterior, valor_nuevo)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        usuario,
        accion,
        tabla,
        registro_id,
        str(valor_anterior),
        str(valor_nuevo)
    ))
    conn.commit()
    conn.close()


# ===================== DB CONN =====================
>>>>>>> 2fddc01 (Proyecto Flask + Supabase listo para deploy en Vercel)
def is_postgres():
    return os.getenv("DATABASE_URL") is not None


def get_db_connection():
    database_url = os.getenv("DATABASE_URL")

    if database_url:
<<<<<<< HEAD
=======
        import psycopg2
        from psycopg2.extras import RealDictCursor
>>>>>>> 2fddc01 (Proyecto Flask + Supabase listo para deploy en Vercel)
        conn = psycopg2.connect(database_url, cursor_factory=RealDictCursor)
        return conn
    else:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn


def query_placeholder():
    return "%s" if is_postgres() else "?"


@login_manager.user_loader
def load_user(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    p = query_placeholder()

    cursor.execute(f"SELECT * FROM Users WHERE id = {p}", (user_id,))
    user_row = cursor.fetchone()
    conn.close()

    if user_row:
        return User(user_row['id'], user_row['username'], user_row['password'])
    return None


<<<<<<< HEAD
=======
# ===================== RUTAS =====================
>>>>>>> 2fddc01 (Proyecto Flask + Supabase listo para deploy en Vercel)
@app.route('/')
def index():
    return redirect('/login')


@app.route('/login', methods=['GET', 'POST'])
def login():
    session.permanent = True

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db_connection()
        cursor = conn.cursor()
        p = query_placeholder()

        cursor.execute(f"SELECT * FROM Users WHERE username = {p}", (username,))
        user_row = cursor.fetchone()
        conn.close()

        if user_row and bcrypt.check_password_hash(user_row['password'], password):
            user = User(user_row['id'], user_row['username'], user_row['password'])
            login_user(user)
            return redirect('/registro_ofrenda')

        return "Credenciales incorrectas. Inténtalo de nuevo."

    return render_template('login.html')


@app.route('/registro_ofrenda', methods=['GET', 'POST'])
@login_required
def registro_ofrenda():
    if request.method == 'POST':
        monto = request.form['monto']
        monto = monto.replace('.', '').replace(',', '.')

        try:
            monto = float(monto)
        except ValueError:
            monto = 0.0

        fecha = datetime.now().strftime('%Y-%m-%d')

        conn = get_db_connection()
        cursor = conn.cursor()
        p = query_placeholder()

        cursor.execute(
            f"INSERT INTO Ofrendas (monto, fecha, usuario_id) VALUES ({p}, {p}, {p})",
            (monto, fecha, current_user.id)
        )
        conn.commit()
<<<<<<< HEAD
        conn.close()

=======
        id_nuevo = cursor.lastrowid
        conn.close()

        # ===================== Historial INSERT =====================
        valor_nuevo = {'monto': monto, 'fecha': fecha, 'usuario_id': current_user.id}
        insertar_historial(current_user.username, 'INSERT', 'Ofrendas', id_nuevo, None, valor_nuevo)

>>>>>>> 2fddc01 (Proyecto Flask + Supabase listo para deploy en Vercel)
        return redirect('/registro_ofrenda')

    return render_template('registro_ofrenda.html')


@app.route('/ver_ofrendas')
@login_required
def ver_ofrendas():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
        SELECT Ofrendas.id, Ofrendas.monto, Ofrendas.fecha, Users.username
        FROM Ofrendas
        JOIN Users ON Ofrendas.usuario_id = Users.id
        ORDER BY Ofrendas.id DESC
    ''')
    ofrendas = cursor.fetchall()
    conn.close()

    return render_template('ver_ofrendas.html', ofrendas=ofrendas)


@app.route('/eliminar_ofrenda/<int:ofrenda_id>', methods=['GET'])
@login_required
def eliminar_ofrenda(ofrenda_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    p = query_placeholder()

    cursor.execute(
        f"SELECT monto, fecha, usuario_id FROM Ofrendas WHERE id = {p}",
        (ofrenda_id,)
    )
    ofrenda = cursor.fetchone()
    conn.close()

    if not ofrenda or ofrenda['usuario_id'] != current_user.id:
        return redirect('/ver_ofrendas')

    return render_template(
        'confirmar_eliminacion.html',
        ofrenda_id=ofrenda_id,
        monto=ofrenda['monto'],
        fecha=ofrenda['fecha']
    )


@app.route('/confirmar_eliminacion/<int:ofrenda_id>', methods=['POST'])
@login_required
def confirmar_eliminacion(ofrenda_id):
    codigo = request.form['codigo']
    CODIGO_SEGURIDAD = "1234"

    conn = get_db_connection()
    cursor = conn.cursor()
    p = query_placeholder()

    if codigo != CODIGO_SEGURIDAD:
        cursor.execute(
            f"SELECT monto, fecha FROM Ofrendas WHERE id = {p}",
            (ofrenda_id,)
        )
        ofrenda = cursor.fetchone()
        conn.close()

        return render_template(
            'confirmar_eliminacion.html',
            ofrenda_id=ofrenda_id,
            monto=ofrenda['monto'],
            fecha=ofrenda['fecha'],
            error="Código incorrecto. Intenta nuevamente."
        )

<<<<<<< HEAD
    cursor.execute(
        f"SELECT usuario_id FROM Ofrendas WHERE id = {p}",
=======
    # Obtener valores antes de eliminar
    cursor.execute(
        f"SELECT monto, fecha, usuario_id FROM Ofrendas WHERE id = {p}",
>>>>>>> 2fddc01 (Proyecto Flask + Supabase listo para deploy en Vercel)
        (ofrenda_id,)
    )
    ofrenda = cursor.fetchone()

    if ofrenda and ofrenda['usuario_id'] == current_user.id:
<<<<<<< HEAD
=======
        valor_anterior = {'monto': ofrenda['monto'], 'fecha': ofrenda['fecha'], 'usuario_id': ofrenda['usuario_id']}
        insertar_historial(current_user.username, 'DELETE', 'Ofrendas', ofrenda_id, valor_anterior, None)

>>>>>>> 2fddc01 (Proyecto Flask + Supabase listo para deploy en Vercel)
        cursor.execute(
            f"DELETE FROM Ofrendas WHERE id = {p}",
            (ofrenda_id,)
        )
        conn.commit()

    conn.close()
    return redirect('/ver_ofrendas')


@app.template_filter('format_currency')
def format_currency(value):
    try:
        num = float(value)
    except (ValueError, TypeError):
        return value

    formatted = f"{num:,.2f}"
    formatted = formatted.replace(',', 'X').replace('.', ',').replace('X', '.')
    return formatted


<<<<<<< HEAD
=======
@app.route('/historial')
@login_required
def ver_historial():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Historial ORDER BY fecha DESC")
    logs = cursor.fetchall()
    conn.close()
    return render_template('ver_historial.html', logs=logs)


>>>>>>> 2fddc01 (Proyecto Flask + Supabase listo para deploy en Vercel)
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/login')


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)