import mysql.connector
from mysql.connector import errorcode

def conectar():
    """
    Establece la conexión con la base de datos MySQL.
    Asegúrate de que el servicio de MySQL esté en ejecución.
    """
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="1234",
            database="techsupport_cloud",
            port=3306
        )
        return db

    except mysql.connector.Error as err:
        raise errorcode(err)