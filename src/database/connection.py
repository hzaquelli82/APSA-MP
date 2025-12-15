"""
Módulo de conexión a la base de datos MySQL.

Proporciona context managers para gestionar conexiones de forma segura,
asegurando que se cierren automáticamente incluso en caso de errores.
"""
import mysql.connector
from contextlib import contextmanager
from typing import Any, Generator

from mysql.connector.connection import MySQLConnection
from mysql.connector.cursor import MySQLCursor


@contextmanager
def get_mysql_connection(
    host: str,
    port: int,
    user: str,
    password: str,
    database: str
) -> Generator[MySQLConnection, None, None]:
    """
    Context manager para conexión MySQL.
    
    Asegura que la conexión se cierre automáticamente al salir del bloque with.
    
    Args:
        host: Dirección del servidor MySQL
        port: Puerto de conexión
        user: Usuario de la base de datos
        password: Contraseña del usuario
        database: Nombre de la base de datos
    
    Yields:
        MySQLConnection: Objeto de conexión activa.
    
    Raises:
        mysql.connector.Error: Si no se puede establecer la conexión.
    
    Example:
        with get_mysql_connection(**db_config) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM formulas")
    """
    connection = None
    try:
        connection = mysql.connector.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database
        )
        yield connection
    finally:
        if connection and connection.is_connected():
            connection.close()


@contextmanager
def get_cursor(connection: MySQLConnection, dictionary: bool = True) -> Generator[MySQLCursor, None, None]:
    """
    Context manager para obtener un cursor de la conexión.
    
    Args:
        connection: Conexión MySQL activa
        dictionary: Si True, retorna resultados como diccionarios
    
    Yields:
        MySQLCursor: Cursor para ejecutar consultas.
    """
    cursor = None
    try:
        cursor = connection.cursor(dictionary=dictionary)
        yield cursor
    finally:
        if cursor:
            cursor.close()


def test_connection(
    host: str,
    port: int,
    user: str,
    password: str,
    database: str
) -> tuple[bool, str]:
    """
    Prueba la conexión a la base de datos.
    
    Args:
        host: Dirección del servidor MySQL
        port: Puerto de conexión
        user: Usuario de la base de datos
        password: Contraseña del usuario
        database: Nombre de la base de datos
    
    Returns:
        Tupla (éxito: bool, mensaje: str) indicando el resultado de la prueba.
    """
    try:
        with get_mysql_connection(host, port, user, password, database) as conn:
            if conn.is_connected():
                server_info = conn.get_server_info()
                return True, f"✅ Conexión exitosa. Versión MySQL: {server_info}"
    except mysql.connector.Error as e:
        return False, f"❌ Error de conexión: {e}"
    except Exception as e:
        return False, f"❌ Error inesperado: {e}"
    
    return False, "❌ No se pudo establecer la conexión"
