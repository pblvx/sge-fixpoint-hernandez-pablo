# Pruébalo Tema 10: Filtrar nombres que empiezan por 'M' con lista por comprensión
lista_nombres = ['Marcos', 'Lucía', 'Miriam', 'Carlos', 'Mateo', 'Sofía']
empiezan_por_m = [nombre for nombre in lista_nombres if nombre.startswith('M')]

print(f'Nombres originales: {lista_nombres}')
print(f'Empiezan por M: {empiezan_por_m}')