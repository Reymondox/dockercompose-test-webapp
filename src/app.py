from flask import Flask
import mysql.connector
from db_config import db_config

app = Flask(__name__)

@app.route('/')
def hello():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("SELECT 'Conexión exitosa a MySQL!'")
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        return f"Hola Mundo! {result[0]}"
    except Exception as e:
        return f"Error al conectar con la base de datos: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)