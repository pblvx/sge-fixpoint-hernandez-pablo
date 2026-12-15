# Pruébalo Tema 11 en Odoo: Función tiene_datos(partner) que comprueba email y teléfono
def tiene_datos(partner):
    """Devuelve True solo si el contacto tiene tanto email como teléfono."""
    return bool(partner.email and partner.phone)

resultado = [f'{p.name} -> ¿Datos completos?: {tiene_datos(p)}' for p in records]
raise UserError('\n'.join(resultado))