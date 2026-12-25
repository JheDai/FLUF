
# FLUFF - Backend Configuration

## 1. Propósito

El módulo Core centraliza la configuración general del backend.
Su objetivo es separar los parámetros de configuración del
código funcional de la aplicación.

## 2. Archivo de configuración

**Ubicación:** `backend/app/core/config.py`

Este archivo utiliza Pydantic Settings para cargar y validar
las variables de entorno de FLUFF.

## 3. Variables de entorno

Las variables de entorno contienen parámetros que pueden
cambiar entre entornos de desarrollo, pruebas y producción.

Actualmente se utiliza:

| Variable | Descripción |
|---|---|
| DATABASE_URL | Dirección de conexión con PostgreSQL |

## 4. Archivo .env

**Ubicación:** `backend/.env`

Contiene los valores privados de configuración del entorno
local. No debe incluirse en el repositorio Git.

## 5. Dependencias

- pydantic-settings: lectura y validación de variables
  de entorno.

## 6. Consideraciones de seguridad

- No almacenar contraseñas directamente en el código.
- No publicar el archivo `.env`.
- Mantener `.env` excluido mediante `.gitignore`.
- Utilizar variables de entorno seguras en producción.

## 7. Database Connection

**Ubicación:** `backend/app/database/connection.py`

Este módulo establece la infraestructura de comunicación
entre la aplicación y PostgreSQL.

### Componentes

- `engine`: administra el grupo de conexiones con PostgreSQL.
- `SessionLocal`: permite crear sesiones para ejecutar
  operaciones sobre la base de datos.
- `Base`: clase declarativa que sirve como punto de partida
  para definir las entidades y tablas de FICTECH.

### Tecnología

- SQLAlchemy: ORM y gestor de conexiones.
- Psycopg: controlador de PostgreSQL.

### Arquitectura

La configuración de conexión se obtiene desde
`app/core/config.py`, evitando almacenar credenciales
directamente en el código fuente.

## 8. Database Connection Test

**Ubicación:** `backend/app/main.py`

Se implementó un endpoint para comprobar la disponibilidad
de PostgreSQL desde el backend.

### Endpoint

`GET /database/status`

### Funcionamiento

1. FastAPI recibe una solicitud HTTP.
2. El endpoint utiliza el motor SQLAlchemy.
3. Se establece una conexión con PostgreSQL.
4. Se ejecuta la consulta `SELECT 1`.
5. Si la consulta funciona, se confirma la conexión.

### Respuestas

**Conexión exitosa (HTTP 200):**

```json
{
    "database": "connected",
    "status": "online"
}
```

**Error de conexión (HTTP 503):**

La API informa que PostgreSQL no está disponible.

### Propósito

Esta prueba verifica la integración inicial entre
FastAPI, SQLAlchemy, Psycopg y PostgreSQL.
No crea ni modifica tablas de la base de datos.
