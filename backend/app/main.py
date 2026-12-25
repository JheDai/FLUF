
"""
FICTECH - Main Application

Punto de entrada del backend.
Inicializa FastAPI y expone los primeros endpoints
de la aplicación.
"""

from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

# Importamos el motor de conexión con PostgreSQL.
from app.database.connection import engine


# --------------------------------------------------
# 1. APPLICATION INITIALIZATION
# --------------------------------------------------

app = FastAPI(
    title="FLUFF API",
    version="0.1.0",
    description="API de gestión contable y financiera de FLUFF."
)


# --------------------------------------------------
# 2. ROOT ENDPOINT
# --------------------------------------------------

@app.get("/")
def root():
    """
    Endpoint principal de la API.
    Comprueba que el backend esté funcionando.
    """
    return {
        "message": "Bienvenido a FLUFF",
        "status": "online"
    }


# --------------------------------------------------
# 3. DATABASE HEALTH CHECK
# --------------------------------------------------

@app.get("/database/status")
def database_status():
    """
    Comprueba la comunicación entre FastAPI y PostgreSQL.

    Ejecuta una consulta SQL sencilla (SELECT 1).
    Si la consulta funciona, la conexión está operativa.
    """
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "database": "connected",
            "status": "online"
        }

    except SQLAlchemyError:
        # Devuelve un error HTTP 503 si la base de datos
        # no está disponible o no puede responder.
        raise HTTPException(
            status_code=503,
            detail="No fue posible conectar con PostgreSQL."
        )
