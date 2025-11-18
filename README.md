# Prueba de consulta de precios de divisas

Este proyecto es un script en Python que realiza las siguientes funciones:

1. Obtiene el precio actual del Dólar (USD) y el Euro (EUR) en Pesos Chilenos (CLP) utilizando la API pública de [mindicador.cl](https://mindicador.cl/api).
2. Genera un archivo de texto con el nombre `tc_YYYY-MM-DD.txt` que contiene:
   - La fecha y hora de la consulta.
   - El valor del Dólar y el Euro en CLP.
3. Genera un gráfico de barras comparativo entre el valor del Dólar y el Euro, guardado como `grafico_tasas.png` en la carpeta `data/`.

## Uso

1. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```
2. Ejecuta el script:
   ```
   python main.py
   ```

## Resultados

- El archivo de texto y el gráfico se guardan en la carpeta `data/`.
- Asegúrate de que la carpeta `data/` exista antes de ejecutar el programa.
