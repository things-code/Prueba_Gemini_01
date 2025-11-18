# main.py
# Script principal para obtener el precio del Dólar y Euro y guardarlo en un archivo de texto.
# Simulación de tasas y guardado con manejo de errores.

import requests
from datetime import datetime
import os
import matplotlib.pyplot as plt

def obtener_tasas_reales():
    """
    Obtiene el precio real del Dólar y Euro en CLP usando la API pública de mindicador.cl.
    Retorna un diccionario con los valores.
    """
    try:
        url = "https://mindicador.cl/api"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        usd_clp = data['dolar']['valor']
        eur_clp = data['euro']['valor']
        return {
            "USD": round(usd_clp, 2),
            "EUR": round(eur_clp, 2)
        }
    except Exception as e:
        print(f"Error al obtener tasas reales: {e}")
        return None


def generar_grafico_tasas(tasas, carpeta="data"):
    """
    Genera un gráfico de barras comparando el valor del Dólar y Euro en CLP.
    Guarda la imagen en la carpeta indicada como grafico_tasas.png
    """
    fecha_actual = datetime.now().strftime("%Y-%m-%d")
    nombres = ['Dólar', 'Euro']
    valores = [tasas['USD'], tasas['EUR']]
    colores = ['#1f77b4', '#ff7f0e']  # Azul y naranja

    plt.figure(figsize=(6, 6))
    barras = plt.bar(nombres, valores, color=colores)
    plt.title(f'Comparativa de Divisas (CLP) - {fecha_actual}')
    plt.ylabel('Valor en Pesos')

    # Etiquetas con el valor exacto encima de cada barra
    for barra, valor in zip(barras, valores):
        plt.text(barra.get_x() + barra.get_width()/2, valor + max(valores)*0.01, f'{valor:,.2f}',
                 ha='center', va='bottom', fontsize=12, fontweight='bold')

    plt.tight_layout()
    ruta_imagen = os.path.join(carpeta, 'grafico_tasas.png')
    try:
        plt.savefig(ruta_imagen)
        plt.close()
        print(f'Gráfico guardado correctamente en {ruta_imagen}')
    except Exception as e:
        print(f'Error al guardar el gráfico: {e}')


def guardar_tasas_en_archivo(tasas, carpeta="data"):
    """
    Guarda las tasas en un archivo de texto con la fecha actual en la carpeta indicada.
    El archivo se llama tc_YYYY-MM-DD.txt
    Maneja errores de escritura.
    """
    fecha_actual = datetime.now().strftime("%Y-%m-%d")
    hora_actual = datetime.now().strftime("%H:%M:%S")
    nombre_archivo = f"tc_{fecha_actual}.txt"
    ruta_archivo = os.path.join(carpeta, nombre_archivo)
    try:
        with open(ruta_archivo, "w", encoding="utf-8") as f:
            f.write(f"Fecha: {fecha_actual} Hora: {hora_actual}\n")
            f.write(f"Dólar (USD): {tasas['USD']} CLP\n")
            f.write(f"Euro (EUR): {tasas['EUR']} CLP\n")
        print(f"Archivo guardado correctamente en {ruta_archivo}")
    except Exception as e:
        print(f"Error al guardar el archivo: {e}")


if __name__ == "__main__":
    # Obtener tasas reales
    tasas = obtener_tasas_reales()
    if tasas:
        # Generar gráfico
        generar_grafico_tasas(tasas)
        # Guardar en archivo
        guardar_tasas_en_archivo(tasas)
    else:
        print("No se pudieron obtener las tasas reales.")
