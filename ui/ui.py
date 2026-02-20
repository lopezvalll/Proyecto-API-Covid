"""
Módulo: ui
Descripción:
Este módulo gestiona la interacción con el usuario,
incluyendo la solicitud de datos y la visualización de resultados.
"""

import pandas as pd


def solicitar_datos_usuario() -> tuple:
    """
    Solicita al usuario el departamento y el límite de registros.

    Retorna:
        tuple: (nombre_departamento, limite_registros)
    """

    nombre_departamento = input("Ingrese el nombre del departamento: ").strip()
    limite_registros = input("Ingrese el número de registros a consultar: ").strip()

    return nombre_departamento, int(limite_registros)


def mostrar_resultados(dataframe_resultado: pd.DataFrame) -> None:
    """
    Muestra los resultados en pantalla con formato adecuado.

    Parámetros:
        dataframe_resultado (pd.DataFrame): DataFrame con los resultados.
    """

    print("\n===== RESULTADOS DE LA CONSULTA =====\n")

    if dataframe_resultado.empty:
        print("No se encontraron registros para el departamento indicado.\n")
    else:
        print(dataframe_resultado.to_string(index=False))
        print("\nTotal de registros encontrados:", len(dataframe_resultado))
