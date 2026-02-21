"""
Módulo: api
Descripción:
Este módulo gestiona la conexión con la API de Datos Abiertos Colombia
y consulta los casos positivos de COVID-19 según el departamento indicado.
"""

import pandas as pd
from sodapy import Socrata


def crear_cliente_api() -> Socrata:
    """
    Crea y retorna un cliente de conexión con la API pública.
    """
    return Socrata("www.datos.gov.co", None)


def consultar_datos_api(cliente: Socrata, departamento: str, limite: int) -> list:
    """
    Realiza la consulta a la API filtrando directamente por departamento.
    """
    return cliente.get(
        "gt2j-8ykr",
        where=f"departamento_nom = '{departamento.upper()}'",
        limit=limite
    )


def convertir_a_dataframe(datos: list) -> pd.DataFrame:
    """
    Convierte la respuesta JSON de la API en un DataFrame.
    """
    return pd.DataFrame.from_records(datos)


def seleccionar_y_renombrar_columnas(df: pd.DataFrame) -> pd.DataFrame:
    """
    Selecciona únicamente las columnas necesarias y las renombra
    para una mejor presentación.
    """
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
        if clave in df.columns
    }

    df_filtrado = df[list(columnas_disponibles.keys())]
    df_filtrado.rename(columns=columnas_disponibles, inplace=True)

    return df_filtrado


def obtener_casos_por_departamento(nombre_departamento: str, limite_registros: int) -> pd.DataFrame:
    """
    Función principal del módulo.
    Coordina todo el proceso de consulta y transformación de datos.
    """
    try:
        cliente = crear_cliente_api()
        datos = consultar_datos_api(cliente, nombre_departamento, limite_registros)

        if not datos:
            return pd.DataFrame()

        df = convertir_a_dataframe(datos)
        df_final = seleccionar_y_renombrar_columnas(df)

        return df_final

    except Exception as error:
        print(f"Error al consultar la API: {error}")
        return pd.DataFrame()