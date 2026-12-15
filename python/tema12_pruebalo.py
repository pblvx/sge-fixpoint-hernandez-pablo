# Pruébalo Tema 12: Convertir '12,5' a float capturando el ValueError de la coma
dato = '12,5'

try:
    numero = float(dato)
except ValueError:
    print(f"Error al convertir '{dato}' directamente; cambiando ',' por '.'...")
    numero = float(dato.replace(',', '.'))

print(f'Resultado convertido: {numero} (tipo: {type(numero).__name__})')