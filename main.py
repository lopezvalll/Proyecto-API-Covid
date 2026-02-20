"""
Archivo principal: main.py
Descripción:
Este archivo coordina la ejecución del programa.
Conecta la interfaz de usuario con el módulo de la API.
"""

from api.api import obtener_casos_por_departamento

from ui.ui import solicitar_datos_usuario, mostrar_resultados


def ejecutar_aplicacion():
    """
    Función principal que controla el flujo del programa.
    """

    # Solicitar datos al usuario
    nombre_departamento, limite_registros = solicitar_datos_usuario()

    # Consultar datos en la API
    datos_covid = obtener_casos_por_departamento(
        nombre_departamento,
        limite_registros
    )

    # Mostrar resultados
    mostrar_resultados(datos_covid)


# Punto de entrada del programa
if __name__ == "__main__":
    ejecutar_aplicacion()
