# Tema 8: Condicionales if, elif, else y valores evaluados como falso
total = 640.0
if total >= 500:
    nivel = 'oro'
elif total >= 200:
    nivel = 'plata'
else:
    nivel = 'bronce'
print(f'Con {total} € el cliente es {nivel}')

email = ''
if not email:
    print('Falta el email')