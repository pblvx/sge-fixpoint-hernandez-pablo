# Tema 3: Operadores aritméticos, comparación y formato con f-strings
unidades = 3
precio = 19.99
total = unidades * precio
iva = total * 0.21

print(f'Total sin IVA: {total:.2f} €')
print(f'IVA: {iva:.2f} €')
print(f'¿Pedido grande? {total > 50}')
print(f'17 // 5 = {17 // 5}  y  17 % 5 = {17 % 5}')