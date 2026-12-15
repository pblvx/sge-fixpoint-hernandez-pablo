# Pruébalo Tema 6 en Odoo: Mostrar nombre y teléfono de 5 contactos con search_read
registros = env['res.partner'].search_read([], ['name', 'phone'], limit=5)
resultado = []

for contacto in registros:
    tel = contacto['phone'] if contacto['phone'] else 'Sin teléfono'
    resultado.append(f"{contacto['name']} -> {tel}")

raise UserError('\n'.join(resultado))