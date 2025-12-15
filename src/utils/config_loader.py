"""
Módulo para cargar la configuración desde .secrets/config.json de forma segura.

Este módulo proporciona funciones para obtener las credenciales de la base de datos
sin exponer información sensible en el código fuente.
"""
import json
from pathlib import Path
from typing import Any


def get_project_root() -> Path:
    """
    Obtiene la ruta raíz del proyecto APSA-MP.
    
    Returns:
        Path: Ruta absoluta a la raíz del proyecto.
    """
    # El proyecto root es 2 niveles arriba de este archivo (src/utils/config_loader.py)
    return Path(__file__).parent.parent.parent


def load_config(config_path: str | None = None) -> dict[str, Any]:
    """
    Carga la configuración desde el archivo config.json.
    
    Args:
        config_path: Ruta opcional al archivo de configuración.
                    Si no se proporciona, usa .secrets/config.json
    
    Returns:
        Diccionario con la configuración completa.
    
    Raises:
        FileNotFoundError: Si el archivo de configuración no existe.
        json.JSONDecodeError: Si el archivo no es un JSON válido.
    """
    if config_path is None:
        config_path = get_project_root() / ".secrets" / "config.json"
    else:
        config_path = Path(config_path)
    
    if not config_path.exists():
        raise FileNotFoundError(
            f"Archivo de configuración no encontrado: {config_path}\n"
            "Por favor, crea el archivo basándote en .secrets/config.example.json"
        )
    
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def get_database_config(config_path: str | None = None) -> dict[str, Any]:
    """
    Obtiene específicamente la configuración de la base de datos.
    
    Args:
        config_path: Ruta opcional al archivo de configuración.
    
    Returns:
        Diccionario con los parámetros de conexión a la base de datos:
        - host: Dirección del servidor
        - port: Puerto de conexión
        - user: Usuario de la base de datos
        - password: Contraseña
        - database_name: Nombre de la base de datos
    """
    config = load_config(config_path)
    return config.get("database", {})


def get_ssh_config(config_path: str | None = None) -> dict[str, Any] | None:
    """
    Obtiene la configuración del túnel SSH si está disponible.
    
    Args:
        config_path: Ruta opcional al archivo de configuración.
    
    Returns:
        Diccionario con los parámetros SSH o None si no está configurado:
        - host: Servidor SSH
        - port: Puerto SSH
        - user: Usuario SSH
        - pkey_path: Ruta a la llave privada
    """
    config = load_config(config_path)
    return config.get("ssh", None)
