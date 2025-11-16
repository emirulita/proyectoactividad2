from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

# conexión a la base de datos
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# ruta principal que muestra los datos de las tablas unidas
@app.route('/')
def index():
    conn = get_db_connection()
    rows = conn.execute('''
        SELECT 
            pacientes.id_paciente,
            pacientes.nombre,
            pacientes.apellido,
            pacientes.dni,
            visitas.id_visita,
            visitas.fecha,
            visitas.motivo,
            visitas.imagenes
        FROM pacientes
        INNER JOIN visitas
        ON pacientes.id_paciente = visitas.id_paciente
    ''').fetchall()
    conn.close()
    return render_template('index.html', rows=rows)

if __name__ == '__main__':
    app.run(debug=True)