"""
Módulo: api
Descripción:
Este módulo se encarga de realizar la conexión con la API del portal
Datos Abiertos Colombia y consultar los casos positivos de COVID-19
según el departamento indicado por el usuario.
"""

import pandas as pd
from sodapy import Socrata


def crear_cliente_api():
    """Crea y retorna el cliente de conexión con la API pública."""
    return Socrata("www.datos.gov.co", None)


def consultar_dataset(cliente, limite_registros: int):
    """Consulta el dataset oficial de COVID-19."""
    return cliente.get("gt2j-8ykr", limit=limite_registros)


def convertir_a_dataframe(resultados):
    """Convierte los resultados JSON en un DataFrame."""
    return pd.DataFrame.from_records(resultados)


def filtrar_por_departamento(dataframe: pd.DataFrame, nombre_departamento: str):
    """Filtra los registros por departamento."""
    if "departamento_nom" not in dataframe.columns:
        raise ValueError("La columna 'departamento_nom' no existe en el dataset.")

    return dataframe[
        dataframe["departamento_nom"].str.upper() == nombre_departamento.upper()
    ]


def seleccionar_columnas(dataframe: pd.DataFrame):
    """Selecciona y renombra las columnas necesarias."""

    columnas_requeridas = {
        "ciudad_municipio_nom": "Ciudad",
        "departamento_nom": "Departamento",
        "edad": "Edad",
        "fuente_tipo_contagio": "Tipo de Contagio",
        "estado": "Estado"
    }

    columnas_disponibles = {
        clave: valor
        for clave, valor in columnas_requeridas.items()
        if clave in dataframe.columns
    }

    dataframe_final = dataframe[list(columnas_disponibles.keys())]
    dataframe_final = dataframe_final.rename(columns=columnas_disponibles)

    return dataframe_final


def obtener_casos_por_departamento(nombre_departamento: str, limite_registros: int) -> pd.DataFrame:
    """
    Función principal que coordina el proceso completo.
    """

    try:
        cliente = crear_cliente_api()
        resultados = consultar_dataset(cliente, limite_registros)
        dataframe = convertir_a_dataframe(resultados)

        dataframe_filtrado = filtrar_por_departamento(dataframe, nombre_departamento)

        if dataframe_filtrado.empty:
            return pd.DataFrame()

        return seleccionar_columnas(dataframe_filtrado)

    except Exception as error:
        print(f"Error al consultar la API: {error}")
        return pd.DataFrame()
