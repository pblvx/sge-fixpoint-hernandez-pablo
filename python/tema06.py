# Tema 6: Diccionarios (pares clave-valor), get() y recorrido con items()
cliente = {'name': 'Ana Ruiz', 'email': 'ana@mail.es', 'compras': 3}
cliente['telefono'] = '600111222'  # Añadir nueva clave
cliente['compras'] += 1            # Modificar valor existente

print(cliente['name'])
print(cliente.get('ciudad', 'sin ciudad'))
for clave, valor in cliente.items():
    print(f'{clave}: {valor}')