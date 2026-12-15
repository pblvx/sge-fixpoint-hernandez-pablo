# Pruébalo Tema 3: Precio final de un móvil de 299 € con 15 % de descuento
precio_inicial = 299.0
porcentaje_descuento = 15
importe_descuento = precio_inicial * (porcentaje_descuento / 100)
precio_final = precio_inicial - importe_descuento

print(f'Precio original: {precio_inicial:.2f} €')
print(f'Descuento ({porcentaje_descuento}%): -{importe_descuento:.2f} €')
print(f'Precio final: {precio_final:.2f} €')