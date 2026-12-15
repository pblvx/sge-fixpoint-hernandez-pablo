# Pruébalo Tema 11: Función precio_final con IVA (21 %) y descuento opcional
def precio_final(precio, descuento=0):
    """Calcula el precio tras aplicar el descuento (en %) y sumar el 21% de IVA."""
    precio_con_descuento = precio * (1 - descuento / 100)
    return round(precio_con_descuento * 1.21, 2)

print(f'100 € sin descuento + IVA: {precio_final(100)} €')
print(f'250 € con 20% descuento + IVA: {precio_final(250, descuento=20)} €')