# Pruébalo Tema 13: Clase Movil y subclase MovilReacondicionado usando super()
class Movil:
    """Representa un teléfono móvil nuevo con su precio base."""

    def __init__(self, marca, modelo, precio):
        self.marca = marca
        self.modelo = modelo
        self.precio = precio

    def con_iva(self):
        """Devuelve el precio con el 21% de IVA incluido."""
        return round(self.precio * 1.21, 2)


class MovilReacondicionado(Movil):
    """Subclase que aplica un 20% de descuento sobre el precio con IVA."""

    def con_iva(self):
        return round(super().con_iva() * 0.80, 2)


movil_nuevo = Movil('Samsung', 'Galaxy S24', 600)
movil_reacond = MovilReacondicionado('Samsung', 'Galaxy S24', 600)

print(f'{movil_nuevo.marca} {movil_nuevo.modelo} nuevo (con IVA): {movil_nuevo.con_iva()} €')
print(f'{movil_reacond.marca} {movil_reacond.modelo} reacondicionado (20% dto): {movil_reacond.con_iva()} €')