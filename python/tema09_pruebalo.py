# Pruébalo Tema 9: Tabla de multiplicar del 7 usando for y range(1, 11)
numero = 7
print(f'--- Tabla del {numero} ---')

for multiplicador in range(1, 11):
    resultado = numero * multiplicador
    print(f'{numero} x {multiplicador} = {resultado}')