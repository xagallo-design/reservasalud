"""Muestra temporal para verificar el analisis estatico."""

import sqlalchemy


def prueba_estatica(consulta: str):
    return sqlalchemy.text(consulta)
