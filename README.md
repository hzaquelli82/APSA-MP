# 🏭 APSA-MP - Sistema de Cálculo de Requerimientos de Materia Prima

Sistema de cálculo de requerimientos de materia prima para una fábrica de alimentos balanceados.

## 📋 Descripción

Este proyecto conecta a una base de datos MySQL de producción a través de un túnel SSH seguro, consulta las fórmulas habilitadas y calcula cuánta materia prima se necesita basándose en una carga de producción simulada o real.

## 🚀 Inicio Rápido

### 1. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 2. Configurar credenciales

Crea el archivo `.secrets/config.json` basándote en `.secrets/config.example.json`:

```bash
cp .secrets/config.example.json .secrets/config.json
```

Luego edita `.secrets/config.json` con tus credenciales reales.

### 3. Probar la conexión

Ejecuta el notebook de prueba:

```bash
jupyter notebook test_conexion_db.ipynb
```

## 📁 Estructura del Proyecto

```
APSA-MP/
├── .secrets/
│   ├── config.json           # Credenciales (NO en git)
│   └── config.example.json   # Plantilla de configuración
├── src/
│   ├── database/             # Módulos de conexión DB
│   │   ├── __init__.py
│   │   └── connection.py     # Context managers para SSH + MySQL
│   ├── services/             # Lógica de negocio
│   │   ├── __init__.py
│   │   └── formula_service.py # Consultas de fórmulas
│   ├── utils/                # Utilidades
│   │   ├── __init__.py
│   │   └── config_loader.py  # Cargador de configuración
│   └── __init__.py
├── test_conexion_db.ipynb    # Notebook de prueba
├── requirements.txt          # Dependencias
├── AGENT_GUIDE.md           # Guía para agentes IA
└── README.md                # Este archivo
```

## 🔧 Uso

### Desde Python

```python
from src.utils.config_loader import load_config, get_ssh_config, get_database_config
from src.database.connection import database_connection
from src.services.formula_service import get_active_formulas

# Cargar configuración
config = load_config()
ssh_config = get_ssh_config(config)
db_config = get_database_config(config)

# Conectar y obtener fórmulas activas
with database_connection(ssh_config, db_config) as conn:
    df_formulas = get_active_formulas(conn)
    print(df_formulas)
```

### Desde Jupyter Notebook

Ver `test_conexion_db.ipynb` para ejemplos completos de:
- ✅ Conexión a la base de datos
- ✅ Extracción de fórmulas activas
- ✅ Análisis de ingredientes
- ✅ Exportación a CSV

## 📊 Funcionalidades Principales

- **Conexión Segura**: Túnel SSH + MySQL con context managers
- **Gestión de Fórmulas**: Obtener fórmulas activas/inactivas
- **Análisis de Ingredientes**: Consultar composición de fórmulas
- **Exportación de Datos**: Guardar DataFrames en CSV
- **Logging Detallado**: Seguimiento de operaciones

## 🗄️ Base de Datos

### Tablas Principales

1. **formulas**: Fórmulas de productos
   - `NroID`: ID de la fórmula
   - `Nombre`: Nombre de la fórmula
   - `VT`: Estado (1=Activa, 0=Inactiva)

2. **datosx**: Relación fórmula-ingrediente
   - `IDF`: ID de la fórmula (FK)
   - `IDP`: ID del producto (FK)
   - `Set`: Cantidad en kg

3. **productox**: Materias primas
   - `NroID`: ID del producto
   - `Nombre`: Nombre del producto
   - `stock_actual`: Stock disponible

## 🔒 Seguridad

- ⚠️ **NUNCA** subas credenciales al repositorio
- ✅ Usa `.secrets/config.json` (ignorado por git)
- ✅ Las llaves SSH se referencias por ruta, no se copian
- ✅ Context managers aseguran cierre de conexiones

## 📝 Notas para Desarrolladores

- Ver `AGENT_GUIDE.md` para guías detalladas de desarrollo
- Seguir PEP 8 para estilo de código
- Usar type hints en todas las funciones
- Escribir docstrings descriptivos

## 📄 Licencia

Proyecto interno de APSA.
