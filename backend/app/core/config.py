
"""
FLUFF - Core Configuration

Centraliza la configuración general del backend.
Las variables sensibles y específicas del entorno se
obtienen desde el archivo .env.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Define las variables de configuración de FICTECH.

    BaseSettings permite leer automáticamente valores
    desde variables de entorno y archivos .env.
    """

    # Dirección de conexión con la base de datos PostgreSQL.
    DATABASE_URL: str

    # Configuración de lectura del archivo .env.
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )


# Instancia centralizada de configuración.
# Otros módulos podrán importar este objeto para
# acceder a las variables de configuración.
settings = Settings()
