import mysql.connector
from datetime import datetime

class DatabaseModel:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host='localhost',
            port='3306',
            user='root',
            password='',
            database='formulario'
        )
        self.cursor = self.connection.cursor()

    def close_connection(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()

    def login(self, username, password):
        sql = "SELECT usuario, contraseña FROM formulario WHERE usuario=%s AND contraseña=%s"
        self.cursor.execute(sql, (username, password))
        result = self.cursor.fetchone()
        return result is not None

    def get_user_info(self, username, password):
        sql = """SELECT Identificacion, Nombre, Apellidos, edad, carrera, fecha_nacimiento,
                        numero_celular, ciudad, ruta FROM formulario WHERE usuario=%s AND contraseña=%s"""
        self.cursor.execute(sql, (username, password))
        result = self.cursor.fetchone()
        if result:
            return {
                'dni': result[0], 'nombre': result[1], 'apellido': result[2],
                'edad': result[3], 'carrera': result[4], 'fecha_nac': result[5],
                'celular': result[6], 'ciudad': result[7], 'ruta': result[8]
            }
        return None

    def register(self, data):
        if self.check_existing_user(data['usuario'], data['contraseña']):
            return False
        fecha_sql = datetime.strptime(data['fecha_nac'], '%d/%m/%Y').strftime('%Y-%m-%d')
        sql = """INSERT INTO formulario (Identificacion, Nombre, Apellidos, edad, carrera, fecha_nacimiento,
                                         numero_celular, ciudad, usuario, contraseña, ruta)
                 VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
        values = (data['dni'], data['nombre'], data['apellido'], data['edad'], data['carrera'],
                  fecha_sql, data['celular'], data['ciudad'], data['usuario'], data['contraseña'], data['ruta'])
        self.cursor.execute(sql, values)
        self.connection.commit()
        return True

    def check_existing_user(self, username, password):
        sql = "SELECT usuario, contraseña FROM formulario"
        self.cursor.execute(sql)
        results = self.cursor.fetchall()
        return any(username == r[0] and password == r[1] for r in results)

    def update_user(self, username, password, updates):
        if not updates:
            return False
        # Filtrar updates para evitar campos vacíos o inválidos
        valid_updates = {k: v for k, v in updates.items() if v}
        if not valid_updates:
            return False
        set_clause = ', '.join(f"{k}=%s" for k in valid_updates.keys())
        values = list(valid_updates.values()) + [username, password]
        sql = f"UPDATE formulario SET {set_clause} WHERE usuario=%s AND contraseña=%s"
        self.cursor.execute(sql, values)
        self.connection.commit()
        return self.cursor.rowcount > 0