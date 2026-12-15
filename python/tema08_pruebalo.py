# Pruébalo Tema 8: Clasificar una nota numérica entre 0 y 10
nota = 8.75

if nota < 0 or nota > 10:
    calificacion = 'Nota fuera de rango'
elif nota < 5:
    calificacion = 'Suspenso'
elif nota < 7:
    calificacion = 'Aprobado'
elif nota < 9:
    calificacion = 'Notable'
else:
    calificacion = 'Sobresaliente'

print(f'Con un {nota}, la calificación es: {calificacion}')