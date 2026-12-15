# Tema 11: Definición de funciones con def, parámetros por defecto y docstring
def clasificar(total, umbral_oro=500):
    """Devuelve el nivel del Club según lo gastado."""
    if total >= umbral_oro:
        return 'oro'
    if total >= 200:
        return 'plata'
    return 'bronce'

print(clasificar(640))
print(clasificar(250))
print(clasificar(640, umbral_oro=1000))