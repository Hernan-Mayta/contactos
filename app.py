from flask import Flask, request, render_template, redirect
import sqlite3

app = Flask(__name__)

# Crear base de datos
def init_database():
    conn = sqlite3.connect("contactos.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS contactos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            correo TEXT NOT NULL,
            celular TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_database()

# Listado
@app.route('/')
def index():
    conn = sqlite3.connect("contactos.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contactos")
    contactos = cursor.fetchall()
    conn.close()
    return render_template('index.html', contactos=contactos)

# Formulario nuevo
@app.route('/create')
def create():
    return render_template('create.html')

# Guardar
@app.route('/save', methods=['POST'])
def save():
    nombre = request.form['nombre']
    correo = request.form['correo']
    celular = request.form['celular']

    conn = sqlite3.connect("contactos.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO contactos (nombre, correo, celular)
        VALUES (?, ?, ?)
    """, (nombre, correo, celular))
    conn.commit()
    conn.close()

    return redirect('/')

# Editar
@app.route('/edit/<int:id>')
def edit(id):
    conn = sqlite3.connect("contactos.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contactos WHERE id = ?", (id,))
    contacto = cursor.fetchone()
    conn.close()

    return render_template('edit.html', contacto=contacto)

# Actualizar
@app.route('/update', methods=['POST'])
def update():
    id = request.form['id']
    nombre = request.form['nombre']
    correo = request.form['correo']
    celular = request.form['celular']

    conn = sqlite3.connect("contactos.db")
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE contactos
        SET nombre=?, correo=?, celular=?
        WHERE id=?
    """, (nombre, correo, celular, id))
    conn.commit()
    conn.close()

    return redirect('/')

# Eliminar
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect("contactos.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM contactos WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=5002)