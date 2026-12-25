
"""
FICTECH - Database Connection

Configura la comunicación entre el backend y PostgreSQL
utilizando SQLAlchemy.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Importamos la configuración centralizada de FICTECH.
from app.core.config import settings


# --------------------------------------------------
# 1. DATABASE ENGINE
# --------------------------------------------------

# Crea el motor de conexión con PostgreSQL.
# pool_pre_ping comprueba que una conexión del grupo
# de conexiones siga activa antes de utilizarla.
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True
)


# --------------------------------------------------
# 2. DATABASE SESSION
# --------------------------------------------------

# Define cómo se crearán las sesiones de base de datos.
# Una sesión permite ejecutar operaciones sobre los datos.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


# --------------------------------------------------
# 3. DECLARATIVE BASE
# --------------------------------------------------

# Clase base para los modelos de SQLAlchemy.
# Las futuras entidades de FICTECH heredarán de esta clase.
class Base(DeclarativeBase):
    pass
