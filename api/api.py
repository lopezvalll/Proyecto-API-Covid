"""
Módulo: api
Descripción:
Este módulo se encarga de realizar la conexión con la API del portal
Datos Abiertos Colombia y consultar los casos positivos de COVID-19
según el departamento indicado por el usuario.
"""

import pandas as pd
from sodapy import Socrata


def obtener_casos_por_departamento(nombre_departamento: str, limite_registros: int) -> pd.DataFrame:
    """
    Consulta la API de Datos Abiertos y retorna un DataFrame con los
    casos de COVID-19 filtrados por departamento.

    Parámetros:
        nombre_departamento (str): Nombre del departamento a consultar.
        limite_registros (int): Número máximo de registros a obtener.

    Retorna:
        pd.DataFrame: DataFrame con los datos filtrados.
    """

    try:
        # Crear cliente de conexión con la API pública
        cliente_api = Socrata("www.datos.gov.co", None)

        # Realizar la consulta al dataset oficial (ID: gt2j-8ykr)
        resultados = cliente_api.get(
            "gt2j-8ykr",
            limit=limite_registros
        )

        # Convertir los resultados (JSON) en un DataFrame
        dataframe_casos = pd.DataFrame.from_records(resultados)

        # Verificar que la columna exista antes de filtrar
        if "departamento_nom" not in dataframe_casos.columns:
            raise ValueError("La columna 'departamento_nom' no existe en el dataset.")

        # Filtrar registros por departamento (insensible a mayúsculas/minúsculas)
        dataframe_filtrado = dataframe_casos[
            dataframe_casos["departamento_nom"].str.upper() == nombre_departamento.upper()
        ]

        # Validar si se encontraron resultados
        if dataframe_filtrado.empty:
            return pd.DataFrame()

        # Diccionario de columnas requeridas y nombres más legibles
        columnas_requeridas = {
            "ciudad_municipio_nom": "Ciudad",
            "departamento_nom": "Departamento",
            "edad": "Edad",
            "fuente_tipo_contagio": "Tipo de Contagio",
            "estado": "Estado"
        }

        # Filtrar solo las columnas que existan realmente en el DataFrame
        columnas_disponibles = {
            clave: valor
            for clave, valor in columnas_requeridas.items()
            if clave in dataframe_filtrado.columns
        }

        dataframe_final = dataframe_filtrado[list(columnas_disponibles.keys())]

        # Renombrar columnas para mejor presentación
        dataframe_final.rename(columns=columnas_disponibles, inplace=True)

        return dataframe_final

    except Exception as error:
        # En caso de error, mostrar mensaje claro
        print(f"Error al consultar la API: {error}")
        return pd.DataFrame()
