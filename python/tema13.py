# Tema 13: Clases, constructor __init__, métodos y herencia con super()
class Cliente:
    def __init__(self, nombre, ventas):
        self.nombre = nombre
        self.ventas = ventas

    def total(self):
        return sum(self.ventas)

    def descripcion(self):
        return f'{self.nombre}: {self.total():.2f} €'


class ClienteEmpresa(Cliente):  # Hereda de Cliente
    def total(self):
        return super().total() * 1.10  # Reutiliza el método padre y añade un 10%


ana = Cliente('Ana Ruiz', [120.0, 80.5])
reparalia = ClienteEmpresa('Reparalia S.L.', [460.0])

print(ana.descripcion())
print(reparalia.descripcion())