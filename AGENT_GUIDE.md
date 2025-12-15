# **🤖 GUÍA PARA EL AGENTE DE DESARROLLO (AGENT\_GUIDE.md)**

Este documento sirve como la fuente de verdad para cualquier Agente de IA (Antigravity, Devin, Copilot) que trabaje en este repositorio.

## **I. 🎯 Misión del Proyecto**

Objetivo: Desarrollar un sistema de cálculo de requerimientos de materia prima para una fábrica de alimentos balanceados.  
Funcionalidad Core: El sistema debe conectarse a una base de datos de producción (MySQL) a través de un túnel seguro (SSH), consultar las fórmulas habilitadas y calcular cuánta materia prima se necesita basándose en una carga de producción simulada o real.

## **II. 🔒 Gestión de Secretos y Seguridad (CRÍTICO)**

**Regla Cero:** NUNCA escribas credenciales, contraseñas, IPs o llaves privadas directamente en el código fuente.

### **Estructura de Secretos**

Los datos sensibles se almacenan en la carpeta .secrets/ en la raíz del proyecto.

* **Archivo Real:** .secrets/config.json (Este archivo está en .gitignore y contiene las claves reales).  
* **Plantilla:** .secrets/config.example.json (Usa este archivo para entender la estructura de JSON requerida).

### **Datos Requeridos**

El agente debe asumir que el archivo de configuración contiene:

1. **SSH:** Host, Puerto, Usuario, Ruta a la llave privada (PKey path).  
2. **MySQL:** Host (generalmente 127.0.0.1 o localhost relativo al túnel), Puerto, Usuario, Password, Nombre de la DB.

## **III. 🗺️ Arquitectura del Código**

El código debe seguir una estructura modular en src/:

* **src/database/**:  
  * Debe manejar el contexto del Túnel SSH (sshtunnel).  
  * Debe manejar la conexión MySQL (mysql.connector o SQLAlchemy).  
  * *Patrón:* Usar Context Managers (with statement) para asegurar que el túnel y la conexión se cierren automáticamente.  
* **src/services/**:  
  * calculation\_service.py: Contiene la lógica matemática de la explosión de materiales.  
  * formula\_service.py: Obtiene las recetas de la base de datos.  
* **src/models/**:  
  * Definiciones de datos usando dataclasses o Pydantic.  
  * Ejemplos: Formula, Ingrediente, RequerimientoTotal.  
* **src/utils/**:  
  * config\_loader.py: Script para leer .secrets/config.json de forma segura.

## **IV. 🧪 Lógica de Negocio y Base de Datos**

### **Tablas Principales (Esquema Esperado)**

El agente debe generar consultas SQL compatibles con esta estructura:

1. **formulas**:  
   * NroID (INT), Nombre (VARCHAR), VT (tinyint(1): 1=ACTIVA, 0=INACTIVA).  
   * *Filtro:* Solo se deben calcular fórmulas con estado \= 'ACTIVA'.  
2. **datosx**:  
   * IDF (FK), IDP (FK), Set (FLOAT).  
   * *Nota:* La cantidad suele ser por kilogramo de producto por batch.
3. **productox**:  
   * NroID (INT), Nombre (VARCHAR), stock\_actual (FLOAT).

### **Algoritmo de Cálculo**
 
   Para cada materia prima 'x', el requerimiento total se calcula sumando las cantidades de 'x' necesarias para cada lote de producción 'i' en las diferentes fórmulas activas.  
   
   $$\text{Total MP}_x = \sum_{i=1}^{n} (\text{Producción de Lote}_i \times \text{Cantidad de MP}_x \text{ por unidad de Lote en Fórmula}_i)$$

### **Base de datos local**

Se debe crear una base de datos local para almacenar el stock de las materias primas.

## **V. 🎨 Estándares de Código (PEP 8\)**

El código generado debe ser **limpio y moderno**.

1. **Estilo:** Cumplir estrictamente con **PEP 8**.  
   * Usar snake\_case para variables y funciones.  
   * Usar PascalCase para clases.  
   * Indentación de 4 espacios.  
2. **Type Hinting:** Obligatorio para Python 3.10+.  
   * Ejemplo: def obtener\_formulas(filtro: str) \-\> list\[Formula\]:  
3. **Docstrings:** Todas las funciones públicas deben tener docstrings explicativos (Args, Returns, Raises).  
4. **Imports:** Ordenados:  
   1. Librerías estándar (os, json).  
   2. Terceros (sshtunnel, pandas).  
   3. Locales (src.models).

## **VI. Instrucciones de Testing**

* Usar pytest como framework de pruebas.  
* Al crear tests para la base de datos, **siempre usar Mocks** (simulacros) para la conexión SSH y MySQL. No intentar conectarse a la base de datos de producción real durante los tests automáticos.