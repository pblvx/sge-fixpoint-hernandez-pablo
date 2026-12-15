# Tema 9: Bucles for (range, enumerate) y while
for i in range(3):
    print(f'Vuelta {i}')

clientes = ['Ana', 'Luis', 'Marta']
for posicion, nombre in enumerate(clientes, start=1):
    print(f'{posicion}. {nombre}')

stock = 3
while stock > 0:
    print(f'Vendo uno, quedan {stock - 1}')
    stock -= 1